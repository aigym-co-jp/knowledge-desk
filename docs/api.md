# エンドポイントの仕様

| メソッド | パス | 内容 | 成功時 | 失敗時 |
|---|---|---|---|---|
| GET | `/faqs` | 公開中の FAQ の一覧を返す | 200 | — |
| GET | `/faqs/{id}` | 公開中の FAQ を1件返す | 200 | 404（見つからない、または非公開） |
| POST | `/faqs` | FAQ を登録する | 201 | 422（入力の不備） |
| PUT | `/faqs/{id}` | FAQ の質問・回答・分類を書き換える（公開状態は変えない。非公開の FAQ も書き換えられる） | 200 | 404（見つからない）、422（入力の不備） |
| DELETE | `/faqs/{id}` | FAQ を削除する（非公開の FAQ も削除できる。その FAQ への評価も消える） | 204（本文なし） | 404（見つからない） |
| PATCH | `/faqs/{id}/publish` | FAQ の公開・非公開を切り替える | 200 | 404（見つからない） |
| POST | `/faqs/{id}/feedback` | FAQ への評価を投稿する | 201 | 404（見つからない、または非公開）、422（入力の不備） |
| GET | `/faqs/{id}/feedback/summary` | FAQ への評価の集計を返す（非公開の FAQ でも取得できる） | 200 | 404（見つからない） |
| GET | `/categories` | 公開中の FAQ について、カテゴリの名前と件数を返す（`[{"name": "IT", "count": 2}, ...]`。名前の順） | 200 | — |
| GET | `/health` | アプリが動いているかを返す（`{"status": "ok"}`） | 200 | — |

## クエリ

| エンドポイント | クエリ | 既定 | 説明 |
|---|---|---|---|
| `GET /faqs` | `include_unpublished` | `false` | `true` にすると、非公開の FAQ も含めて返す |
| `GET /faqs` | `category` | なし | `人事`、`経理`、`IT`、`総務` のどれか。指定したカテゴリの FAQ だけを返す |
| `GET /faqs` | `page` | 1 | 何ページ目か（1 以上） |
| `GET /faqs` | `per_page` | 20 | 1ページの件数（1〜100） |

- 一覧の並び順は、ID の昇順。
- `page` と `per_page` の両方を省略すると、ページ分けをせずに全件を返す。片方だけを指定すると、もう片方には既定の値が使われる。
- 最後のページより先を指定すると、空の配列が返る。
- 絞り込んだあと、ページで切り出す前の件数が、応答ヘッダー `X-Total-Count` に入る。

```bash
curl -i "http://127.0.0.1:8000/faqs?category=IT&page=1&per_page=10"
```

## FAQ の項目

| 項目 | 型 | 説明 |
|---|---|---|
| `id` | 整数 | 登録時に自動で付く番号 |
| `question` | 文字列 | 質問。前後の空白を除いて 1〜200 文字 |
| `answer` | 文字列 | 回答。前後の空白を除いて 1〜2000 文字 |
| `category` | 文字列 | 分類。`人事`、`経理`、`IT`、`総務` のどれか |
| `is_published` | 真偽値 | 公開しているか。登録時に省略すると `true` |

## 評価の項目

| 項目 | 型 | 説明 |
|---|---|---|
| `id` | 整数 | 投稿時に自動で付く番号（全体での通し番号） |
| `faq_id` | 整数 | 対象の FAQ の番号 |
| `helpful` | 真偽値 | 役に立ったら `true`。投稿のとき必須 |
| `comment` | 文字列または `null` | ひとことコメント。省略できる。前後の空白を除いて 500 文字以下。空白だけなら `null` |

## 評価の集計の項目

| 項目 | 型 | 説明 |
|---|---|---|
| `faq_id` | 整数 | 対象の FAQ の番号 |
| `helpful_count` | 整数 | 役に立った件数 |
| `not_helpful_count` | 整数 | 役に立たなかった件数 |
| `total` | 整数 | 評価の件数 |
| `helpful_rate` | 数値または `null` | 役に立った件数 ÷ 評価の件数。小数第2位までに四捨五入。評価がないときは `null` |

## 例

```bash
curl http://127.0.0.1:8000/faqs/1
```

```json
{
  "question": "有給休暇はどこから申請しますか？",
  "answer": "勤怠システムの「休暇申請」から申請します。取得日の3営業日前までに上長の承認を受けてください。",
  "category": "人事",
  "is_published": true,
  "id": 1
}
```

公開・非公開の切り替えは、本文に `is_published` だけを入れて送る。

```bash
curl -X PATCH http://127.0.0.1:8000/faqs/1/publish   -H "Content-Type: application/json"   -d '{"is_published": false}'
```

## エラーの形

エラーのときは、どのエンドポイントも同じ形の本文を返す。`code` はエラーの種類、`message` は表示に使える文。

```json
{ "error": { "code": "not_found", "message": "FAQ が見つかりません" } }
```

| 場面 | 状態コード | `code` |
|---|---|---|
| 対象が見つからない（存在しないパスを含む） | 404 | `not_found` |
| 入力の不備 | 422 | `validation_error` |
| 許可されていないメソッド | 405 | `method_not_allowed` |
| そのほか | そのまま | `http_error` |

入力の不備のときは、`details` に、不備のある項目と理由が入る。

```json
{
  "error": {
    "code": "validation_error",
    "message": "入力に不備があります",
    "details": [{ "field": "body.answer", "message": "Field required" }]
  }
}
```
