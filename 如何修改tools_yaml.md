# 如何修改 tools.yaml 文件

## 📝 修改前（原始文件）

```yaml
tools:
  - name: createDraft
    description: 创建剪映草稿
    http:
      method: POST
      url: "{{BASE_URL}}/api/v1/draft/create"    # ⬅️ 需要修改这里
```

## ✅ 修改后（实际部署）

假设你的Render网址是：`https://growai-jianying-abc123.onrender.com`

```yaml
tools:
  - name: createDraft
    description: 创建剪映草稿
    http:
      method: POST
      url: "https://growai-jianying-abc123.onrender.com/api/v1/draft/create"
```

## 🔧 具体操作步骤

### 方法1：用记事本修改（Windows）

1. 找到`coze_tools/tools.yaml`文件
2. 右键 → 打开方式 → 记事本
3. 按`Ctrl + H`打开"替换"
4. 查找：`{{BASE_URL}}`
5. 替换为：你的实际网址（不要有斜杠结尾）
   ```
   https://growai-jianying-abc123.onrender.com
   ```
6. 点击"全部替换"
7. 保存文件

### 方法2：用文本编辑器（Mac）

1. 找到`coze_tools/tools.yaml`文件
2. 用"文本编辑"打开
3. 按`Command + F`打开"查找和替换"
4. 查找：`{{BASE_URL}}`
5. 替换为：你的实际网址
6. 点击"全部替换"
7. 保存文件

### 方法3：用VSCode（推荐，如果你有）

1. 用VSCode打开`tools.yaml`
2. 按`Ctrl + H`（Mac用`Command + H`）
3. 在"查找"框输入：`{{BASE_URL}}`
4. 在"替换"框输入：你的实际网址
5. 点击"全部替换"（或按`Ctrl + Alt + Enter`）
6. 保存文件

## ⚠️ 注意事项

### ✅ 正确示例
```
https://growai-jianying-abc123.onrender.com
https://your-app.railway.app
https://your-project.vercel.app
```

### ❌ 错误示例
```
https://growai-jianying-abc123.onrender.com/    # ❌ 结尾不要有斜杠
http://growai-jianying-abc123.onrender.com      # ❌ 必须是https
growai-jianying-abc123.onrender.com             # ❌ 必须有https://
```

## 🧪 验证修改是否正确

修改完成后，打开文件检查：

1. 搜索`{{BASE_URL}}`
2. 如果还能找到，说明有漏改的
3. 所有`{{BASE_URL}}`都应该被替换成实际网址
4. 确认每个URL都以`https://`开头
5. 确认URL结尾没有斜杠`/`

## 📸 修改前后对比

### 修改前（文件中应该有很多这样的）
```yaml
url: "{{BASE_URL}}/api/v1/draft/create"
url: "{{BASE_URL}}/api/v1/draft/{draft_id}/add_image"
url: "{{BASE_URL}}/api/v1/draft/{draft_id}/add_audio"
```

### 修改后（全部被替换）
```yaml
url: "https://growai-jianying-abc123.onrender.com/api/v1/draft/create"
url: "https://growai-jianying-abc123.onrender.com/api/v1/draft/{draft_id}/add_image"
url: "https://growai-jianying-abc123.onrender.com/api/v1/draft/{draft_id}/add_audio"
```

## 💡 小技巧

**如何获取你的Render网址？**

1. 登录Render
2. 进入你的服务（growai-jianying）
3. 页面顶部有个链接，类似：
   ```
   https://growai-jianying-abc123.onrender.com
   ```
4. 复制这个链接
5. 去掉结尾的斜杠（如果有）
6. 用它替换所有`{{BASE_URL}}`

**快速检查：**
```bash
# 在命令行或终端中，进入tools.yaml所在目录
# Windows PowerShell / Mac Terminal / Linux
cat coze_tools/tools.yaml | grep "{{BASE_URL}}"

# 如果没有输出，说明全部替换成功
# 如果有输出，说明还有遗漏
```

## ✅ 完成确认

修改完成后，问自己3个问题：

1. ❓ 所有`{{BASE_URL}}`都被替换了吗？
2. ❓ URL都是`https://`开头吗？
3. ❓ URL结尾没有多余的`/`吗？

如果3个问题都是"是"，那就成功了！🎉

---

**下一步：在Coze中导入修改好的tools.yaml文件**
