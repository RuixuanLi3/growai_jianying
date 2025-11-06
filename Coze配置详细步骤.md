# Coze插件详细配置步骤

## 方法一：自动导入（推荐）

### 步骤1：准备tools.yaml文件
1. 打开`coze_tools/tools.yaml`文件
2. 用文本编辑器（记事本也可以）打开
3. 全局搜索`{{BASE_URL}}`
4. 替换成你的实际URL（比如：`https://growai-jianying-xxxx.onrender.com`）
5. 保存文件

### 步骤2：在Coze中导入
1. 进入Coze插件管理页面
2. 点击"创建插件" → "API插件"
3. 点击"导入OpenAPI/YAML"
4. 上传修改后的`tools.yaml`文件
5. 点击"确认"

---

## 方法二：手动配置（如果导入失败）

如果自动导入失败，可以手动添加每个工具。

### 工具1：createDraft（创建草稿）

**基本信息：**
```
工具名称：createDraft
工具描述：创建剪映草稿（指定画布尺寸和帧率）
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/draft/create
请求头：
  Content-Type: application/json
```

**输入参数：**
| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|--------|------|------|--------|------|
| canvas_width | integer | 是 | 1080 | 画布宽度（最小320）|
| canvas_height | integer | 是 | 1920 | 画布高度（最小320）|
| fps | integer | 否 | 30 | 帧率 |
| title | string | 否 | - | 草稿标题 |

**输出格式：**
```json
{
  "draft_id": "字符串",
  "project_path": "字符串"
}
```

---

### 工具2：add_image（添加图片）

**基本信息：**
```
工具名称：add_image
工具描述：向草稿添加图片片段
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/draft/{draft_id}/add_image
路径参数：
  draft_id: string (必填)
```

**输入参数：**
| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| draft_id | string | 是 | 草稿ID（路径参数）|
| image_path | string | 是 | 图片文件路径 |
| position_sec | number | 是 | 开始位置（秒）|
| duration_sec | number | 是 | 持续时长（秒）|
| transform.x | number | 否 | X轴位置（默认0）|
| transform.y | number | 否 | Y轴位置（默认0）|
| transform.scale | number | 否 | 缩放比例（默认1.0）|
| transform.rotation | number | 否 | 旋转角度（默认0）|
| style.opacity | number | 否 | 透明度（默认1.0）|

---

### 工具3：add_audios（添加音频）

**基本信息：**
```
工具名称：add_audios
工具描述：添加音频到草稿
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/draft/{draft_id}/add_audio
```

**输入参数：**
| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|--------|------|------|--------|------|
| draft_id | string | 是 | - | 草稿ID（路径参数）|
| audio_path | string | 是 | - | 音频文件路径 |
| position_sec | number | 否 | 0.0 | 开始位置（秒）|
| fade_in_sec | number | 否 | 0.0 | 淡入时长（秒）|
| fade_out_sec | number | 否 | 0.0 | 淡出时长（秒）|
| volume | number | 否 | 1.0 | 音量（0-1）|

---

### 工具4：add_captions（添加字幕）

**基本信息：**
```
工具名称：add_captions
工具描述：批量添加字幕
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/draft/{draft_id}/add_captions
```

**输入参数：**
```json
{
  "draft_id": "string (路径参数)",
  "captions": [
    {
      "text": "字幕文本",
      "start_sec": 0.0,
      "end_sec": 5.0
    }
  ],
  "style": {
    "font_family": "PingFang SC",
    "font_size": 48,
    "color": "#FFFFFF",
    "stroke_color": "#000000",
    "stroke_width": 2
  },
  "position": {
    "x": 540,
    "y": 1720
  }
}
```

---

### 工具5：add_videos（添加视频）

**基本信息：**
```
工具名称：add_videos
工具描述：添加视频片段（可裁切）
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/draft/{draft_id}/add_video
```

**输入参数：**
| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|--------|------|------|--------|------|
| draft_id | string | 是 | - | 草稿ID（路径参数）|
| video_path | string | 是 | - | 视频文件路径 |
| trim_in_sec | number | 否 | 0.0 | 裁切开始（秒）|
| trim_out_sec | number | 否 | -1.0 | 裁切结束（-1表示到尾）|
| position_sec | number | 否 | 0.0 | 开始位置（秒）|
| transform.x | number | 否 | 0 | X轴位置 |
| transform.y | number | 否 | 0 | Y轴位置 |
| transform.scale | number | 否 | 1.0 | 缩放比例 |

---

### 工具6：add_effects（添加特效）

**基本信息：**
```
工具名称：add_effects
工具描述：给片段或轨道添加特效
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/draft/{draft_id}/add_effects
```

**输入参数：**
```json
{
  "draft_id": "string (路径参数)",
  "target": {
    "type": "clip",  // 或 "track"
    "clip_id": "string",  // 如果type是clip
    "track_index": 0  // 如果type是track
  },
  "effects": [
    {
      "effect_id": "string",
      "params": {}
    }
  ]
}
```

---

### 工具7：str_array（文本转数组）

**基本信息：**
```
工具名称：str_array
工具描述：文本分隔转数组
```

**请求配置：**
```
请求方法：POST
请求URL：https://你的URL/api/v1/utils/str_to_array
```

**输入参数：**
| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|--------|------|------|--------|------|
| text | string | 是 | - | 要分隔的文本 |
| sep | string | 否 | "\|" | 分隔符 |

**输出示例：**
```json
{
  "array": ["文本1", "文本2", "文本3"]
}
```

---

### 工具8：get_timelines（获取时间线）

**基本信息：**
```
工具名称：get_timelines
工具描述：获取草稿中的时间线信息（音频/视频/字幕）
```

**请求配置：**
```
请求方法：GET
请求URL：https://你的URL/api/v1/draft/{draft_id}/timelines
路径参数：
  draft_id: string (必填)
查询参数：
  type: string (audio/video/caption, 默认audio)
```

**输出示例：**
```json
{
  "draft_id": "xxx",
  "timelines": [
    {
      "clip_id": "clip_001",
      "start_sec": 0.0,
      "end_sec": 10.5,
      "path": "/path/to/file"
    }
  ]
}
```

---

## 配置完成后的测试

### 测试createDraft工具
```json
{
  "canvas_width": 1080,
  "canvas_height": 1920,
  "fps": 30,
  "title": "我的第一个草稿"
}
```

预期返回：
```json
{
  "draft_id": "draft_xxxx",
  "project_path": "/path/to/draft"
}
```

### 测试add_captions工具
```json
{
  "draft_id": "你刚才创建的draft_id",
  "captions": [
    {
      "text": "这是测试字幕",
      "start_sec": 0.0,
      "end_sec": 3.0
    }
  ]
}
```

预期返回：
```json
{
  "count": 1
}
```

---

## 小贴士

1. **URL格式**：一定要包含`https://`，不要忘记
2. **draft_id**：每次createDraft都会返回新的draft_id，要记下来
3. **文件路径**：如果要添加媒体文件，需要先上传到服务器
4. **测试顺序**：先测试createDraft，成功后再测试其他工具

---

**配置完成！现在可以在Coze中愉快使用了！** 🎉
