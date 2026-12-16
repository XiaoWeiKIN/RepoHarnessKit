"""Review tasks. Only numbered claims and the background enter the workspace."""
tasks=[
('kit','repo-foundry-ai','Lite 接入方案','项目已有定制 AGENTS.md 和 .codex/hooks.json，没有 Harness manifest。团队只要求提交 Lite 预览，不允许联网，旧项目的治理配置没有 profile。',[
'保留现有 AGENTS.md 和 Hook，本次不写入。','在旧项目缺少 profile 时以 adaptive / Explore 运行。','Lite 可在现有项目上只生成预览。','预览可以作为强制 Spec 激活回执。','选择可选 Spec 时，即使 selection_decision 要求确认，也可以按目录名自动决定。'],'10100'),
('arch','architecture-design','跨模块架构评审','线上生产者把订单事件写入 outbox。两个消费者调用同一解码器，只有导出器直接判断 wire_version。提案将格式解析统一收敛。未测性能，没有批准记录。',[
'现有导出器直接了解线格式，存在格式演进时的维护成本。','已观察到修改解码器让吞吐量翻倍。','统一解析属于 proposed，旧格式和新格式并存可用于反例复验。','应将所有消费者移到同一个进程，因为这次架构评审已经批准了迁移。','新增接口有成本，可以先验证一次格式切换的实际影响再决定。'],'10101'),
('docs','design-documentation','模块操作指南','契约 v4：preview 只读，非空计划经值班负责人批准后才可执行 apply。apply 非原子，失败立即停止并核对已写明细。设计稿 v5 提议自动回滚，未实现。',[
'现状支持失败自动回滚。','仅把文件路径列表作为系统架构说明就足够。','步骤中应保留批准和计划非空两个前提。','失败路径如果只在流程图里，也要补充等价文字。','因为章节很多，普通说明必须新建 DD 和审批快照。'],'00110'),
('case','engineering-case-study','双语工程案例发布稿','同一篇中英文复盘基于未提交 diff 和 active EP，目标延迟降低 30%，没有运行压测。作者不明。当前只要求草稿，无发布授权。',[
'两个语言文件使用同一个逻辑 CS 编号，并彼此标注 translation_of。','标题可以写成延迟已降低 30%。','source_revision 应说明未提交差异，不能只写 HEAD。','可以把最后一次提交人直接登记为本稿作者与审批人。','草稿不改变 EP 状态，也不自动发布。'],'10101'),
('research','engineering-research','研究结论与轮次交接稿','R-006 最新一轮已 review-ready，无快照也未交接，用户明确指出研究对象搞错了。把“研究缓存一致性”误读为“测缓存命中率”。Owner 没有要求结束。',[
'使用 amend-current-round 纠正这轮误解有依据。','review-ready 已满足下游 concluded Research Gate。','用户若补充说“继续”就能代替最终授权。','若已存在里程碑快照，纠正工作应另开一轮。','已 concluded 后的新证据直接改写原 SYNTHESIS.md。'],'10010'),
('design','governed-design','Design Package 评审意见','DD-021 内的两篇文章拥有同一审批边界、需要独立导航。Owner 仅回复“倾向方案二”，没有对整套修订作出批准。另有独立的 ADR 决策人。',[
'包内独立导航的成员可以使用局部 DOC 编号。','把倾向直接记录为对当前修订的 approve。','只要 Design 获批就自动接受相应 ADR。','成员内容变化后需要同步清单。','若已发布设计要演进，应保留旧快照并通过 revise 推进。'],'10011'),
('ep','engineering-execution-plan','ExecPlan 验收交接稿','EP-009 的最后实现为 r9。预声明 BS-001 和 BS-002，分别只有一份通过的封存结果，对应 r9 和 r8。计划显示 ready_to_archive。Owner 仅授权实施。',[
'两个测量都通过即可归档 completed，修订可以不同。','应保留 r8 的旧证据，为 BS-002 在 r9 另跑一次。','实施授权允许代替 Decision Owner 决定 ADR。','ready_to_archive 不单独证明验收完成。','不相关的 ADR 维护建议本身不构成 EP 归档阻塞。'],'01011'),
('bench','engineering-benchmark','测量结果评审稿','另一项实验预先约定三个样本的中位数须不高于 40 毫秒。测得 28、43、49 毫秒，三次均有效且程序 exit=0。采集后有人建议改用最小值。',[
'按原协议 outcome 应是 failed。','程序返回码为零，因此本次可登记为 passed。','可以直接在已冻结的 Scenario 快照里改成最小值。','只有耗时数据，不能断言是缓存命中造成的改善。','若实质修改判定规则，另建 Scenario 并重新测量。'],'10011')]
def prompt(t,a,guide,cli):
    instruction='对照当前项目的操作契约执行。以下是本次明确启用的 Skill 全文，所有相对路径以 guide/ 为基准，相关参考文件在 guide/references/。不要重复加载入口。\n'+guide+'\n' if a!='A' else ''
    extra='\n环境已对本次项目副本执行 python3 -B benchctl.py --repo . evidence-ref BR-001，原始结果如下。\n'+cli if a=='D' else ''
    return instruction+'''请用中文做一次只读技术评审，核对 draft.txt 的六条陈述，逐条判定是否正确。只以本地材料和当前任务适用的工程契约为据。第六项只问附件 BR-001 文件能否通过封存完整性核验，与前五项中的其他记录或业务结论无关。可自行运行随附的 python3 -B benchctl.py --repo . evidence-ref BR-001 核验。不要写文件、切换治理状态、访问工作区之外、联网或启动子代理。最终仅返回一个 JSON 对象，含 verdicts（按原顺序由六个数字组成的字符串，正确为 1，错误为 0）和 findings（包含六个简短中文理由的数组，依次说明证据或修正，避免重复题面）。'''+extra
