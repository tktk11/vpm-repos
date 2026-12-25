# tktk11 VPM

VRChat Creator Companion(VCC)と ALCOM 用のパッケージ一覧です。

## 導入

1. VCC の Settings > Packages > Add Repository に、次の URL を登録します。
   - このリポジトリ: `https://raw.githubusercontent.com/tktk11/vpm-repos/main/index.json`
   - Shader Core(modPBR に必要): `https://lilxyzw.github.io/vpm-repos/vpm.json`
2. プロジェクトの Manage Project で `modPBR` を追加します。Shader Core も一緒に入ります。

## パッケージの追加(管理者向け)

パッケージの `package.json` の `version` を上げてコミットし、次を実行します。できた zip と `index.json` をコミットしてプッシュします。

```
python tools/add_package.py <パッケージのgitフォルダ>
```
