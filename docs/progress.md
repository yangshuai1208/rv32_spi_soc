# Day 02 交接记录

V0.1 评审中。已在独立工作区取得 PicoRV32 选定源码、说明和许可。上游提交号见 third_party/ORIGIN.md。

- 源码一致性已检查。命令 make doctor，结果见 reports/source_check.txt。
- LLVM 19 后端已生成 RV32I 可重定位目标。命令 make probe，结果见 reports/probe.txt 和 reports/probe.dis。未进行用户侧编译器配置、C 前端编译、固件链接及 RTL 仿真。
- D01 的上游提交已有记录，端口绑值为待评审建议。存储器读延迟、允许取指的地址范围仍待确认。
- CPU-001 未验证。下一步在原生接口波形练习中区分取指和数据写入。后续验证首字与镜像一致时再更新 RTM。

cat >> docs/progress.md <<'EOF'

## Day 02 — PicoRV32 源码分析与交叉编译

### 已完成

- 搭建 Windows + WSL Ubuntu + VS Code 开发环境。
- 安装 Git、GCC、Make、Icarus Verilog 和 RISC-V GCC。
- 导入开源 PicoRV32 CPU，保留许可证及上游版本记录。
- 完成 PicoRV32 源码完整性检查。
- 完成 Icarus Verilog 编译与展开检查。
- 分析 CPU 参数配置及 Native Memory Interface。
- 学习 Valid-Ready 总线握手机制。
- 编写 MMIO 寄存器访问测试程序。
- 完成 RV32I 交叉编译及 ELF 文件检查。
- 完成 SW 指令反汇编和机器码分析。
- 追踪 CPU 指令译码、寄存器堆及访存状态机。

### 实验结果

| 检查项目 | 结果 |
|---|---|
| PicoRV32 源码校验 | PASS |
| Icarus 编译检查 | PASS |
| RV32I 交叉编译 | PASS |
| ELF32 架构检查 | PASS |
| MMIO 反汇编检查 | PASS |
| CPU RTL 功能仿真 | 尚未执行 |

### 核心知识

理解 C 语言 MMIO 写操作如何转换为 RISC-V SW 指令，
并进一步对应 CPU 地址、写数据和字节选通信号。

### 下一阶段

- SoC 地址映射与地址译码设计
- ROM/RAM 存储结构设计
- 时钟复位与总线时序设计
EOF
