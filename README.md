# 動脈血氣判讀計算器｜ABG Acid–Base Calculator

這是一個純靜態單頁網頁，可直接部署到 Cloudflare Pages。

## Cloudflare Pages 部署設定

因為此專案目前是純靜態 `index.html`，Cloudflare Pages 設定如下：

- Framework preset：None
- Build command：留空
- Build output directory：`/`
- Production branch：`main`

## 部署步驟

1. 進入 Cloudflare Dashboard
2. 點選 Workers & Pages
3. 點選 Create application
4. 選擇 Pages
5. 選擇 Import an existing Git repository
6. 選擇 GitHub repo：`david810531/davidyu`
7. 使用上方設定部署

## 注意

此工具用於教學與快速輔助判讀，不取代臨床決策。
