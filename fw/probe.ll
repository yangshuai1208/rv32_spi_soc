; A standalone code-generation probe, not boot firmware.
; 1073742344 = 0x40000208 (SPI TXDATA).
target triple = "riscv32-unknown-elf"

define void @write_txdata() {
entry:
  store volatile i32 159, ptr inttoptr (i32 1073742344 to ptr), align 4
  ret void
}
