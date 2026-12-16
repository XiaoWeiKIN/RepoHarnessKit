# 精简版 Harness 实验说明

这个原型用于 APM Control Plane 离线实验。三个入口分别是 [业务文档和关联用例检索](protocol/retrieve.py)、[隔离数据库执行器](protocol/broker.py) 和 [工作区验证客户端](protocol/verify.py)。[实验调度脚本](protocol/run.py) 将它们装入一次性的 C 组副本。没有修改 RepoHarnessKit 的发行版或默认治理流程。

## Agent 实际拿到的内容

1. 在 A 组相同业务资料上，检索器用项目中英文词表选择一个业务主题。它对文档路径和测试路径评分，保留一篇架构文档，以及 HTTP 和存储层各一个集成测试文件。
2. 从文档中选择最多七行原文、合计不超过 1,050 个字符。逐个提取 PostgreSQL 测试函数，附上文件、行号和最多五条断言提示。生成内容含测试失败时的提示文本，需结合原测试判断断言条件。
3. 改动前，在独立空数据库上执行迁移和关联测试，合并结果生成临时项目 AGENTS.md。该次耗时和模型读入文本均纳入统计。
4. Agent 运行 `python3 verify.py` 即可发起复测。客户端只发送请求标识。执行器使用先前确定的用例和原始测试文件，覆盖当前生产 Go 源码，在新库中运行 PostgreSQL 子测试，再将状态与失败信息回传。测试过程中文件发生改变，或所选测试缺失、跳过，均不能产生有效通过记录。
5. 独立评分器再次检查生产代码摘要，运行原有八项 PostgreSQL 测试、十八条隐藏约束和提交版本的普通 Go 测试。客户端不提供访问隐藏检查的接口。

## 如何复核

每份 [C 组记录](observations/) 的 lite 字段保存检索范围、初始执行、后续执行和最终源码摘要。[交付核对](lite-evidence.json) 记录生成的提示是否出现在真实会话输入、测试结果是否回到工具输出，以及通过记录是否仍适用于最终生产代码。

仅查看原型输出时，可在证据副本的 protocol 目录中使用下面的代码。它只根据已保存的输入重建当时的提示，不启动模型或数据库。

~~~python
from pathlib import Path
import json
from retrieve import render

row = json.loads(Path("../observations/receipt-1-C.json").read_text())
lite = row["lite"]
print(render(lite["selection"], lite["initial"]["text"]))
~~~

运行完整实验需按 [冻结的实验协议](../SCENARIO.md) 准备私有临时目录和固定版本依赖。客户端需要配套的执行器进程。仅在核验项目 Hook 和散列后运行宿主程序，运行范围限实验副本。完整重跑会消耗模型用量。重新汇总时，在证据副本的 artifacts 目录执行 `python3 -B summary.py`。

## 适用范围

词表和代码结构针对这个 Go 项目，测试发现依赖现有命名和目录布局。只检查被选择的公开测试可能遗漏其他业务规则。测试期间使用 PostgreSQL 16.12，不能据此推断其他数据库、并发负载或上线环境的效果。C 组相对完整组同时精简指导并增加数据库反馈，不能据此拆分各项收益。
