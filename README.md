# rv32_spi_soc 第 2 天

今天的目标是固定外部 CPU 来源、读懂原生端口并建立可复核的工程目录。上游快照采用 ISC 许可。第三方文件未改动。本目录没有自研 RTL 和 TB。

## 从这里开始

在个人 Linux 或 WSL 中解压，在本文件所在目录逐行运行以下命令。无需联网或安装交叉编译器。

~~~sh
make doctor
make ports
gvim +62 third_party/picorv32/picorv32.v
~~~

第一条命令通过时，三个文件校验成功，随后显示第 62 行的模块声明。第二条打印参数和端口。没有 GVim 时用 vim 代替。只阅读，避免保存改写上游文件。

## 文件导航

- third_party/ORIGIN.md 和 SHA256SUMS 记录版本和校验值。
- docs/cpu.md 是参数表、端口连接建议与两段时序练习。
- reports/probe.dis 和 reports/probe.txt 是本次实际生成的反汇编与 ELF 属性，reports/probe.o 是可重定位目标文件。
- fw/probe.ll 使用 LLVM 中间表示，表达向地址 0x40000208 整字写 0x9F。它缺少启动代码、栈初始化和链接布局，不能直接加载进启动 ROM。
- 可选命令 make probe 依赖 Linux、Python 3、LLVM 19 共享库及 readelf，输出在 build/probe 下。若库名不同可用环境变量 LLVM_LIB 指明兼容的 LLVM 19 共享库。此项独立于 make doctor。尚未验证用户侧 GCC、Clang、链接器及 ROM 镜像流程。
- rtl、tb、dv、sim 和 syn 分别预留给设计、测试平台、验证组件、仿真和综合。

## 从反汇编到硬件请求

本例中 lui 将 0x40000 左移 12 位得到 0x40000000。li 把 159 即 0x9F 放入 a1。sw 使用十进制偏移 520 即 0x208，因此目标是 SPI TXDATA。ret 返回调用点。sw 只对应写发送队列，还需要后续 CMD.START 才能发起串行传输。

验收时在 docs/cpu.md 中核对目标地址、方向、字节选通和完成拍。程序能否启动仍需后续 ROM、CPU 和自检平台联调。
