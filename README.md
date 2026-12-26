# tktk11 VPM

VRChat Creator Companion(VCC)と ALCOM 用のパッケージ一覧です。

## 導入

1. VCC の Settings > Packages > Add Repository に、次の URL を登録します。
   `https://raw.githubusercontent.com/tktk11/vpm-repos/main/index.json`
2. プロジェクトの Manage Project で `modPBR` を追加します。Shader Core も一緒に入ります。

[Shader Core](https://github.com/lilxyzw/Shader-Core) は lilxyzw さんのパッケージ(zlib License)です。この一覧には、modPBR で動作を確かめた版の公式 zip へのリンクを載せています。lilxyzw さんのリポジトリを登録済みでも、同じパッケージとして扱われます。

## パッケージの追加(管理者向け)

パッケージの `package.json` の `version` を上げてコミットし、次を実行します。できた zip と `index.json` をコミットしてプッシュします。

```
python tools/add_package.py <パッケージのgitフォルダ>
```

Shader Core の新しい版は、modPBR で動作を確かめてから、[lilxyzw さんの一覧](https://lilxyzw.github.io/vpm-repos/vpm.json)にあるその版の項目を `index.json` に写します。
