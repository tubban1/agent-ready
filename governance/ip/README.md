# Agent-Ready 知识产权治理 · 评审稿 0.1

2027-01-01 · Draft for review only. No grant, assignment, certification, enrollment or billing. Existing licenses remain unchanged.

本文件夹用于组织审查。合并草案也不代表许可生效、商标注册、签约、收费或客户数据授权。已授予的许可继续依原条款执行。仓库管理权、个人作者身份、公司持有的权利分别核验。

## 先找到对应资产

- [资产台账](assets.csv) 按资产组记录已知事实与缺口。状态只反映本轮核对范围。reviewer 指建议责任角色，权利人未核实一律记为 unknown。
- [许可与贡献](LICENSE_POLICY.md) 处理代码、文档、研究成果及外部贡献。
- [品牌与商业边界](COMMERCIAL_BOUNDARY.md) 处理品牌、数据和科研独立性。
- [伙伴和分成](PARTNER_PROGRAM.md) 仅用于商务设计与算例复核。
- [逐项审查单](REVIEW.md) 用于发布、合作或变更前的权利核查。

## 首轮取证范围

抽查三个 main 快照的根许可、项目说明和相关治理文件。未完成所有文件、历史提交、依赖包、注册簿、劳动合同或专利检索。根目录缺少 LICENSE 不排除文件级或另行约定的许可。

| 快照 | 证据与范围 |
|---|---|
| [总仓库 cfab2c0](https://github.com/tubban1/agent-ready/tree/cfab2c0c70a1496dde52dcbe0ea6241caeaa122c) | 根 LICENSE 返回 404。[职责边界](https://github.com/tubban1/agent-ready/blob/cfab2c0c70a1496dde52dcbe0ea6241caeaa122c/governance/README.md) 允许无需企业账号访问公共方法。 |
| [ARE 5cf0bd1](https://github.com/tubban1/agent-ready-engineering/blob/5cf0bd12530cc3db2e447cf2707bf6a421487ba7/LICENSE) | MIT，署名为 Agent-Ready Engineering contributors。适用范围仍须看文件来源及例外。 |
| [AEnt 3a038c8](https://github.com/tubban1/agent-ready-enterprise/blob/3a038c8c2db38ea6069ed30645b38fe58220fa19/README.md) | 根 LICENSE 返回 404，README 明示尚未选定代码及文档复用许可。 |

## 按什么顺序推进

1. 发布维护人先为每一项拟发行资产记录版本、作者、来源和许可例外。首批核对总仓库工具与模板、AEnt 运行时及依赖。验收要求是每项都有可追溯授权或从发行包排除。
2. 运营方核实签约主体、权利链、品牌与经营模式。未完成前不发授权标志，不启用收费或分成。研究发布走各仓原流程。
3. 数据负责人和独立审查人核对试点材料、客户权限、利益冲突及退出演练。资格撤销后仍能提交操作、缺少回执或审核人存在利益冲突，均应退回整改。

在仓库根目录运行 `python scripts/check_ip.py`。检查只覆盖台账结构、文档连接和分档算例，不能证明权属。
