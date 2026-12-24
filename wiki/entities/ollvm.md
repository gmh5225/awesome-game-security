---
title: OLLVM
kind: entity
topics: [reverse-engineering, anti-cheat]
sources:
  - wiki/sources/descriptions/vertigo-z__ollvm.md
updated: 2026-12-24
confidence: high
---

# OLLVM (Obfuscator-LLVM)

`vertigo-z/ollvm` 是一个将 **Obfuscator-LLVM (OLLVM)** 插件移植到 **LLVM 23** 的开源项目。它为 C 和 C++ 源代码提供了现代编译链级别的保护，通过在编译期对代码进行混淆，从而极大地增加了二进制反编译和篡改的难度。(source: wiki/sources/descriptions/vertigo-z__ollvm.md)

作为 LLVM Pass 插件，它能直接与 Clang 编译器集成，并在编译期间插入以下混淆技术，常用于软件保护、游戏安全防御及反作弊开发中：

## 核心混淆技术

1. **控制流平坦化 (Control Flow Flattening):**
   重构函数的基本块，将其置于一个由状态变量驱动的中心分发器（Dispatcher Loop）结构中，打破原有的 if-else 和循环嵌套，破坏静态反编译器的控制流图 (CFG)。关于此概念的详细分析，请参见 [[concepts/control-flow-flattening]]。
2. **虚假控制流 (Bogus Control Flow):**
   在原有的控制流中插入不可达的死代码块和虚假的分支条件（不透明谓词），在保持原始代码逻辑的同时大幅增加反汇编工具分析的复杂度。
3. **基本块分割 (Basic Block Splitting):**
   将连续的代码基本块切分成多个更小的子块，并使用无条件跳转连接，以便为其他混淆 Pass（如平坦化）创造更多混淆机会。
4. **指令替换 (Instruction Substitution):**
   将标准的算术与逻辑运算（如加、减、异或）替换为功能相同但复杂度更高的等价指令序列，或引入混合布尔算术 (MBA) 表达式。
5. **字符串加密 (String Encryption):**
   对二进制中硬编码的敏感字符串常量进行加密，并在运行时动态解密，从而阻断逆向分析人员通过字符串查找快速定位关键函数或敏感逻辑的企图。

## 逆向与对抗

针对 OLLVM 混淆后的二进制文件，逆向工程界也发展出了多种对抗与去平坦化工具。在游戏安全与逆向分析中，常见的方法和相关实体包括：

- **动态/模拟执行去平坦化：**
  - [[ollvm-unflattener]]：使用 Miasm 符号执行引擎，跟随 BFS 调用，自动重建 CFG 并输出去混淆后的二进制文件。
  - [[anti-ollvm]]：针对 Arm64 架构的模拟执行去平坦化工具，通过识别分发器模式重建 if-else 控制流并用 Keystone 重新生成代码。
- **反编译器级插件与微代码简化：**
  - [[d810]] / [[d810-ng]]：通过 IDA Pro 的微代码接口和 z3 求解器简化 MBA 混淆并恢复控制流。
  - [[binja-d810]]：面向 Binary Ninja 的反混淆工具，提供 MLIL/HLIL 级别的 CFF 和 MBA 修复。
  - [[oo0l1ivvmm]]：基于 IDA Pro 9.x 微代码的高级 OLLVM 去平坦化与分发器链条分析插件。

## 相关项目

- [[dll-ollvm]]：一个基于 LLVM 18 的混淆 Pass 插件，专为手动映射 (Manual Map) 的 Windows DLL 注入加固进行定制，用于躲避反作弊的特征扫描。 (source: wiki/sources/descriptions/R7flex__dll-ollvm.md)

## 相关页面

- [[concepts/control-flow-flattening]]
- [[overviews/reverse-engineering]]
- [[overviews/cheat]]
