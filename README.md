# Tencent Meeting Skills

腾讯会议开放平台 REST API 的 Claude Skills 封装，共 10 个模块、65 个 API 函数。

## Skills 列表

| # | Skill | 功能 | 函数数 |
|---|-------|------|--------|
| 0 | `tencent-meeting-auth` | 鉴权基础 (TC3-HMAC-SHA256 签名客户端) | 1 |
| 1 | `tencent-meeting-meeting` | 会前管理 (创建/修改/取消/查询会议) | 6 |
| 2 | `tencent-meeting-report` | 会议报告 (参会明细/出勤/实时成员/等候室) | 5 |
| 3 | `tencent-meeting-recording` | 录制管理 (列表/地址/删除/共享/智能纪要) | 5 |
| 4 | `tencent-meeting-webinar` | 网络研讨会 (创建/修改/查询/报名管理) | 7 |
| 5 | `tencent-meeting-rooms` | 会议室管理 (预定/释放/查询/设备/日程) | 7 |
| 6 | `tencent-meeting-mra` | 会议室连接器 MRA (状态/布局/举手/呼叫) | 4 |
| 7 | `tencent-meeting-pstn` | PSTN 电话 (外呼/状态/ID查询/通话详单) | 4 |
| 8 | `tencent-meeting-account` | 账户管理 (用户/部门/角色 CRUD) | 15 |
| 9 | `tencent-meeting-control` | 会中控制 (主持人/静音/转写/直播/签到/投票) | 11 |

## 目录结构

```
tencentmeeting/
├── tencent-meeting-auth/          # 鉴权基础（所有 Skill 的依赖）
│   ├── SKILL.md
│   ├── scripts/client.py          # TC3-HMAC-SHA256 签名 HTTP 客户端
│   └── references/auth-docs.md
├── tencent-meeting-meeting/       # 会议管理
│   ├── SKILL.md
│   ├── scripts/api.py
│   └── references/api-docs.md
├── ... (其他 8 个 Skill 结构相同)
├── *.skill                        # 打包好的 .skill 分发文件
└── README.md
```

## 使用前配置

设置以下环境变量（企业自建应用 AK/SK 鉴权）：

```bash
export TENCENT_MEETING_APP_ID="你的企业ID"
export TENCENT_MEETING_SDK_ID="你的应用ID"
export TENCENT_MEETING_SECRET_ID="你的SecretId"
export TENCENT_MEETING_SECRET_KEY="你的SecretKey"
```

## 快速使用示例

```python
import sys
sys.path.insert(0, "/path/to/tencent-meeting-auth/scripts")
sys.path.insert(0, "/path/to/tencent-meeting-meeting/scripts")

from api import create_meeting

resp = create_meeting(
    userid="user001",
    instanceid=1,
    subject="团队周会",
    type=0,
    start_time="2026-03-15 10:00:00",
    end_time="2026-03-15 11:00:00"
)
print(resp)
```

## 基于文档

- [腾讯会议开放平台 REST API 文档](https://cloud.tencent.com/document/product/1095/113415)
