# PicoRV32 集成评审表

下列行号对应 third_party/ORIGIN.md 固定的上游版本。此表给出配置建议，尚未实例化。方向从 CPU 视角定义。

## 参数

| 行号 | 参数 | 计划值 | 依据 |
|---|---|---|---|
| 63–64 | ENABLE_COUNTERS, ENABLE_COUNTERS64 | 1, 1 | 暂沿用上游值。外设计时器独立实现，固件不依赖 CPU 计数器。 |
| 65–66 | ENABLE_REGS_16_31, ENABLE_REGS_DUALPORT | 1, 1 | 保留 x0 至 x31，使用双读端口。 |
| 67 | LATCHED_MEM_RDATA | 0 | 在完成拍提供有效读数据，由核内部锁存。 |
| 72 | COMPRESSED_ISA | 0 | 固件不生成压缩指令。 |
| 73–74 | CATCH_MISALIGN, CATCH_ILLINSN | 1, 1 | 保留非对齐与非法指令检查。 |
| 75–78 | ENABLE_PCPI, ENABLE_MUL, ENABLE_FAST_MUL, ENABLE_DIV | 均为 0 | 禁用外部协处理器与硬件乘除。 |
| 79、82 | ENABLE_IRQ, ENABLE_TRACE | 0, 0 | 固件轮询。SPI 外设事件和 IRQ 输出单独检查。 |
| 86 | PROGADDR_RESET | 0x00000000 | 对应 ROM 首地址，复位赋值位于 1458–1459 行。 |
| 88 | STACKADDR | 0xFFFFFFFF | 保留禁用自动初始化的哨兵值。启动汇编须在调用 C 前把 sp 设为 0x10003FE0。 |

## 端口

| 端口 | 位宽 | 方向 | 连接和检查 |
|---|---|---|---|
| clk | 1 | 输入 | 50 MHz 系统时钟 |
| resetn | 1 | 输入 | 外部复位经系统封装同步释放。核内逻辑在时钟沿检查低电平。 |
| trap | 1 | 输出 | 接验证观察点，正常流程中异常拉高判失败。 |
| mem_valid | 1 | 输出 | 请求有效，等待应答期间保持。 |
| mem_instr | 1 | 输出 | 置 1 标识取指，置 0 标识数据访问。仅在请求有效时解释。 |
| mem_ready | 1 | 输入 | 由选中的 ROM、RAM、桥或默认响应逻辑返回。 |
| mem_addr | 32 | 输出 | 字节地址，本配置按字对齐，送地址译码器。 |
| mem_wdata | 32 | 输出 | 写数据，读操作不检查其值。 |
| mem_wstrb | 4 | 输出 | 0000 读，1111 整字写，其他合法掩码用于 RAM 字节或半字写。 |
| mem_rdata | 32 | 输入 | 在读完成拍返回被选中目标的数据。 |
| mem_la_read, mem_la_write | 各 1 | 输出 | 不使用预告接口，允许留空。 |
| mem_la_addr, mem_la_wdata, mem_la_wstrb | 32, 32, 4 | 输出 | 留空，不能据此提交外设写入。 |
| pcpi_valid, pcpi_insn, pcpi_rs1, pcpi_rs2 | 1, 32, 32, 32 | 输出 | 协处理器关闭，留空。 |
| pcpi_wr, pcpi_rd, pcpi_wait, pcpi_ready | 1, 32, 1, 1 | 输入 | 各按位宽接常量 0。 |
| irq | 32 | 输入 | 接 32 位零，基础版本不进入 CPU ISR。 |
| eoi | 32 | 输出 | 留空。 |
| trace_valid, trace_data | 1, 36 | 输出 | 追踪关闭，留空。 |

不定义 RISCV_FORMAL 时无须连接第 123 行开始的条件端口。其余参数暂用上游默认值。外设只允许对齐的整字访问，CPU 原生口无法仅凭读选通判别窄读。

## 读源码练习

先读 62–100 行，再看 372–373、583–591 和 1458–1459 行。外部总线传输在上升沿 mem_valid 与 mem_ready 同为 1 时完成。当前关闭 C 扩展，第 372 行的压缩预取条件为假。不要把请求有效持续的周期数计成交易笔数。

| 上升沿 | mem_valid | mem_ready | mem_instr | mem_wstrb | mem_addr | 预期 |
|---|---|---|---|---|---|---|
| A | 1 | 0 | 1 | 0000 | 0x00000000 | 等待 ROM |
| B | 1 | 1 | 1 | 0000 | 0x00000000 | 首次取指完成，检查 mem_rdata |
| C | 1 | 0 | 0 | 1111 | 0x40000208 | 等待外设，mem_wdata 为 0x9F |
| D | 1 | 1 | 0 | 1111 | 0x40000208 | 整字写完成一次 |

A/B 和 C/D 是两段独立的手算示例，省略中间活动，不表示 CPU 已经运行。桥还应检查 APB 完成条件和访问错误。
