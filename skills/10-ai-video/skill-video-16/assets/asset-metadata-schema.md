# 素材入库元数据与版权矩阵

> 复制使用。入库必带版权元数据，不明来源默认不可商用。

## 入库元数据 schema

```json
{
  "asset_id": "<hash[:12]>",
  "file": {"format": "mp4/png/wav", "resolution": "1920x1080", "duration": "10s"},
  "source": "ai_generated / pixabay / pexels / artlist / owned / unknown",
  "license": "platform_terms / cc0 / subscription / owned / unknown",
  "commercial_use": true,
  "expires": "YYYY-MM-DD 或 null",
  "tags": ["type:video", "scene:outdoor", "mood:warm", "style:cinematic"],
  "generation_params": {
    "model": "kling-v2",
    "prompt": "...",
    "seed": 12345,
    "tool": "Kling"
  }
}
```

## 许可证矩阵（来源->许可证->商用）

| 来源 | 许可证 | 商用 | 到期 | 备注 |
|------|--------|------|------|------|
| AI 生成 | 平台条款 | 核实后可用 | 平台条款 | 各平台不同 |
| Pixabay | 免版权 | 可 | 无 | 核查署名 |
| Pexels | 免版权 | 可 | 无 | 核查署名 |
| Artlist | 订阅授权 | 订阅期内 | 订阅到期日 | 到期后不可商用 |
| Epidemic Sound | 订阅授权 | 订阅期内 | 订阅到期日 | 同上 |
| UGC/不明 | 未知 | 默认不可商用 | - | 慎用 |

## 标签体系（多维打标）

```
type:   video / image / audio
scene:  indoor / outdoor / studio / nature
mood:   warm / cool / tense / calm
style:  cinematic / anime / documentary
license: cc0 / subscription / owned
```

## 版权风控流程

```
入库 -> 标注许可证+来源+到期日
商用前 -> 校验：许可证允许商用？订阅未到期？来源明确？
不明来源 -> 默认禁用
定期审计 -> 扫描过期/未标注素材
```

## 入库 checklist

- [ ] 计算 hash 作为 asset_id（去重）
- [ ] 标注来源与许可证
- [ ] 标注商用范围与到期日
- [ ] AI 素材记录生成参数（模型/Prompt/种子）
- [ ] 多维标签打全（type/scene/mood/style）
- [ ] 不明来源标记不可商用

## 检索使用

```
按标签检索：tag = "scene:outdoor" AND "mood:warm"
按许可证筛选：commercial_use = true AND expires > today
按来源筛选：source = "ai_generated"
```