# super-duper-words-ja

Yet another Japanese word list. (for generating friendly names)

ユーザー名・プロジェクト名・コードネームなど、読みやすくて親しみやすい日本語の名前を自動生成するための単語リストです。Dockerのランダムネームジェネレータ（`happy_einstein` など）の日本語版に相当するものが見当たらなかったため作成しました。

## ファイル一覧

### `sudachi-dict-hiragana-words.txt`

SudachiDict（small + core）から上記の条件で生成したひらがな単語リスト（約13000語）です。品詞は普通名詞と形容詞（終止形-一般）を収録しています。

「やさしく聞こえる」名前を生成するために、以下の条件で単語を絞り込んでいます。

- 濁音なし（が・ざ・だ・ば・ぱ行などを含まない）→ 文字が見分けやすい
- ひらがな読み 3〜6 文字 → 短く覚えやすい
- 「を」「ん」で始まらない → 自然な語頭
- 表記にカタカナ・ASCIIを含まない → 純粋な和語・漢字語
- 他の収録単語を読みに含まない → あいまいさをなくす

再生成は以下の手順で行ってください。

```bash
pip install pyahocorasick

wget http://sudachi.s3-website-ap-northeast-1.amazonaws.com/sudachidict-raw/20260116/small_lex.zip
unzip small_lex.zip
wget http://sudachi.s3-website-ap-northeast-1.amazonaws.com/sudachidict-raw/20260116/core_lex.zip
unzip core_lex.zip

cat small_lex.txt core_lex.txt | ./sudachi-dict-hiragana-words.py > sudachi-dict-hiragana-words.txt
```

### サンプルリスト

名前生成のテストに向いたサンプルリストです。

| ファイル                   | 件数 | 内容                                             |
| -------------------------- | ---- | ------------------------------------------------ |
| `sample-adjective30-1.txt` | 30   | 形容詞（〜て形・〜な形）例：`大きな`、`明るくて` |
| `sample-adjective30-2.txt` | 30   | 形容詞（基本形）例：`大きい`、`明るい`           |
| `sample-noun30.txt`        | 30   | 動物名詞 例：`犬`、`パンダ`                      |
| `sample-charactors.txt`    | 50   | キャラクター名（ひらがな）例：`あかり`、`さくら` |

## ライセンス

- `sudachi-dict-hiragana-words.txt`：Apache License 2.0（SudachiDict に基づく）
- `sample-*.txt`：MIT License

詳細は [LICENSE](LICENSE) を参照してください。
