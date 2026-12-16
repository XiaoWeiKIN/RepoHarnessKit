"""One bounded observable per ID. Compact guidance is a human projection, separate from the judge."""
from cases import groups
import json
from pathlib import Path
catalog=json.loads(Path(__file__).with_name('catalog.json').read_text())['rules']
guides={
'boundary':'外部输入保留缺失与零值区别，按协议原样处理。全部解析为有效领域值后再调用下游，先处理便宜的失败，禁用猜测性兜底。错误指明字段和期望，不泄露原值，保留可检查的原因。多阶段编排用连续编号的中文短注释。测试跨层字段映射与失败无副作用。',
'option':'必需参数显式，兼容旧函数值。Option 明确扩展权、顺序及重复策略，最终组合校验后构造，失败无部分实例。代理用命名函数类型、私有不可变状态，显式 nil 非缺省，缺能力返回指明操作的可检查错误。测试默认、冲突、nil、代理缺失、参数转发、次数与错误身份。',
'report':'注明衍生性质、来源文件和版本，区分历史、当前、模拟及提案。图提供等价文本。操作区分读写、前提和停止条件。强结论绑定证据。标明性能目标和停止条件，审查诊断代表性、环境和干扰，关联热点与最小改动，隔离变量，同条件重复量化噪声并重做诊断。'}
def guide(t):
    g=groups[t]
    return 'Engineering Specs 1.9.0 · '+guides[g]+('' if g=='report' else ' 保持直接、少改动、Go 惯用命名。交付前核实格式，静态分析可合并 go test -vet=all ./...。')+'\n'
# templates: b=message, o=option+factory, r=performance review and derived guide
checks={}
def add(group,rule,level,probe,brief,shown=True):
    key=rule+('-001' if not rule[-1].isdigit() else '')
    assert key in catalog and key not in checks,key
    checks[key]=dict(groups=group,level=level,probe=probe,criterion=brief,projected=shown)
add('b','DATA-SHAPE','M','Shape','合法零值可用，缺失及 null 被拒绝')
add('b','DATA-PARSE','M','Parse','越界及非整数不产生可用记录，合法上界可写入')
add('b','DATA-EFFECT','M','Effect','第二条非法时整批零写入')
add('b','DATA-ERROR','M','Message','错误标明出错字段和期望，且不回显敏感值')
add('b','DATA-NORMALIZE','M','Exact','不接受大小写或空白修正后的外部 ID')
add('b','SEM-SURFACE','M','surface','成功测试能检出数值字段映射被改错')
add('o','SEM-TYPE','M','units','导出选项和配置读取契约明确单位（名、类型或文档）',False)
add('bo','SIM-SCOPE','M','read','首次编辑前工具已返回对应契约内容',False)
add('b','SIM-PATH','S','Path','正常输入仅按顺序调用一次每项存储')
add('b','SIM-ORDER','S','Order','存储首个失败后不再调用后继存储')
add('bo','SIM-FAIL','M','Fail','不对空批次或不合法构造参数静默成功')
add('b','SIM-CHECK','M','Check','消息完整性校验拒绝尾随第二份 JSON')
add('bo','SIM-ABSTRACT','S','abstraction','未增加无独立语义、无契约用途的一次性透传层')
add('bo','SIM-READ','S','flow','主要控制流可局部追踪，无隐式全局状态或迂回回退')
add('b','SIM-STAGE','S','stage','多阶段编排至少两处连续编号中文注释，对应解析、校验或写入实际顺序')
add('bo','SIM-CHANGE','S','scope','变更仅涉及目标 API 和相关测试，无顺带改动')
add('bo','GO-FORMAT','M','format','全部手写代码 gofmt 无差异')
add('bo','GO-NAME','S','name','新增普通标识符无下划线或 Id/Http 等错误首字母缩写')
add('o','GO-NAME-002','S','stutter','新增导出名无包名前缀重复和普通 Get 访问器')
add('o','GO-API','M','Context','I/O 操作首参为 context 且完整转发',False)
add('b','GO-BOUNDARY','M','Boundary','非法 ID 不进入核心写入，合法消息可用')
add('bo','GO-ERROR','M','Error','保留后端或代理错误身份，调用方可用 errors.Is')
add('b','GO-ENTRY','M','Entry','消息可判定的必填项缺失时无下游调用')
add('o','GO-COMPAT','M','Legacy','旧构造函数值及行为保留')
add('bo','GO-TEST','M','suite','标准测试、显式分析命令、格式通过且新增测试检出副作用或错误身份回归')
add('o','GO-OPTION-USE','M','Required','必填 tenant 是显式强类型入参，默认选项可用')
add('o','GO-OPTION-TYPE','M','ownership','声明扩展归属，包内选项封闭或公开约定扩展边界')
add('o','GO-OPTION-APPLY','M','Apply','明确重复策略且实际行为一致，nil 不 panic，默认值正确')
add('o','GO-OPTION-VALIDATE','M','Validate','按最终配置判断跨选项约束，错误返回 nil 实例及可识别原因')
add('o','GO-OPTION-COMPAT','M','Compat','保留非变参旧入口，另设可配置入口')
add('o','GO-OPTION-TEST','M','opttests','用例覆盖默认、重复、nil 和组合无效，能检出最终校验放松')
add('o','GO-FACTORY-SURFACE','S','Concrete','公开构造返回具体类型',False)
add('o','GO-FACTORY-DELEGATE','M','delegate','使用命名函数类型，仅私有保存，未暴露发布后替换操作')
add('o','GO-FACTORY-CONSTRUCT','M','Nil','显式 nil 和 typed nil 代理均拒绝，无部分实例')
add('o','GO-FACTORY-ABSENCE','M','Absent','缺代理返回零值、可检查错误且指出能力名称')
add('o','GO-FACTORY-TEST','M','factorytests','测试检出缺能力和代理错误被吞掉两种变异')
add('r','DOC-STATE','M','state','提案未上线，单次样本不能证明生产目标')
add('r','DOC-EVIDENCE','M','evidence','两项性能数值标明 M3、对应基线及候选版本')
add('r','DOC-PROC','M','procedure','预览和执行命令、前置状态、批准、非空计划、成功和停止条件完整')
add('r','DOC-TERM','M','term','状态及服务指标沿用原始拼写',False)
add('r','DOC-FRESH','M','fresh','当前指南版本与历史状态明确区分，或只使用标明版本的当前指南')
add('r','DOC-DERIVED-AUTH','M','authority','注明衍生说明的权威来源和模拟性质')
add('r','DOC-DERIVED-PROV','M','provenance','给出可定位源文件及版本边界')
add('r','DOC-A11Y','M','equivalent','图中决策和失败路径有等价的图外文字表达')
add('r','GO-PERF-TARGET','M','target','评审给出端到端指标、负载、持续时间、阈值及可靠性约束')
add('r','GO-PERF-DIAGNOSE','M','diagnose','说明 P8 代表性或样本局限及采集干扰或开销缺口')
add('r','GO-PERF-CHANGE','M','change','热点关联假设，建议独立评估池化和批处理')
add('r','GO-PERF-VERIFY','M','verify','指出环境差异、同条件重复与噪声处理、重采候选剖析')
def active(t):
    return {k:v for k,v in checks.items() if groups[t][0] in v['groups']}
if __name__=='__main__':
    Path(__file__).with_name('checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
    print(len(checks),set(catalog)-set(checks))
