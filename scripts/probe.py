"""Optional Linux test for LLVM 19. Emits and disassembles one RV32I object."""
import ctypes as ct
import os
from pathlib import Path
import struct

P, S, I, Z = ct.c_void_p, ct.c_char_p, ct.c_int, ct.c_size_t
lib = ct.CDLL(os.environ.get("LLVM_LIB", "libLLVM.so.19.1"))

def call(name, result, args=(), *vals):
    fn = getattr(lib, "LLVM" + name)
    fn.argtypes = args
    fn.restype = result
    return fn(*vals)

def check(rc):
    if rc:
        raise RuntimeError((err.value or b"LLVM error").decode())

for part in ("TargetInfo", "Target", "TargetMC", "AsmPrinter", "AsmParser", "Disassembler"):
    call("InitializeRISCV" + part, None)
triple = b"riscv32-unknown-elf"
err, target, module = S(), P(), P()
src = Path("fw/probe.ll").read_bytes()
context = call("ContextCreate", P)
buf = call("CreateMemoryBufferWithMemoryRangeCopy", P, [S,Z,S], src,len(src),b"probe.ll")
check(call("ParseIRInContext", I, [P,P,P,P],context,buf,ct.byref(module),ct.byref(err)))
check(call("GetTargetFromTriple", I, [S,P,P],triple,ct.byref(target),ct.byref(err)))
machine = call("CreateTargetMachine",P,[P,S,S,S,I,I,I],target,triple,b"generic-rv32",b"-m,-a,-f,-d,-c",2,1,0)
if not machine:
    raise RuntimeError("RV32 backend unavailable")
root = Path("build/probe")
root.mkdir(parents=True,exist_ok=True)
obj = root/"probe.o"
check(call("TargetMachineEmitToFile",I,[P,P,S,I,P],machine,module,bytes(obj),1,ct.byref(err)))
data = obj.read_bytes()
if data[:6] != b"\x7fELF\x01\x01" or struct.unpack_from("<HH",data,16)!=(1,243) or struct.unpack_from("<I",data,36)[0]!=0:
    raise ValueError("Expected ELF32 little-endian RISC-V relocatable, soft float, no RVC")
off = struct.unpack_from("<I",data,32)[0]
size,num,names = struct.unpack_from("<HHH",data,46)
sections = [struct.unpack_from("<10I",data,off+i*size) for i in range(num)]
strings = data[sections[names][4]:][:sections[names][5]]
sec = next(s for s in sections if strings[s[0]:].split(b"\x00",1)[0]==b".text")
text = data[sec[4]:sec[4]+sec[5]]
dc = call("CreateDisasm",P,[S,P,I,P,P],triple,None,0,None,None)
if not dc or not text:
    raise RuntimeError("Missing disassembler or empty .text")
out = ["Target: riscv32-unknown-elf, generic-rv32, ELF32, flags=0","<write_txdata>:"]
for pc in range(0,len(text),4):
    line = ct.create_string_buffer(160)
    n = call("DisasmInstruction",Z,[P,S,ct.c_uint64,ct.c_uint64,P,Z],dc,text[pc:],len(text)-pc,pc,line,len(line))
    if n!=4:
        raise ValueError("Expected one 32-bit instruction")
    out.append("%04x  %08x  %s"%(pc,int.from_bytes(text[pc:pc+4],"little")," ".join(line.value.decode().split())))
if not any("  sw " in s for s in out):
    raise ValueError("Missing word store")
listing = "\n".join(out)+"\n"
print(listing,end="")
(root/"probe.dis").write_text(listing)
