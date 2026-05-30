---
title: "Motoki 2026: Sikh Studies 一次資料 索引 (raw/papers/ 蓄積分)"
tldr: "raw/papers/ に蓄積された Sikh 関連文献 29件のカタログ。各エントリにファイル名・推定書誌情報・1行要旨・カテゴリ・[[motoki-2026-research-ideas-hiphop-langar|Langar 論文]]への関連度 (HIGH/MEDIUM/LOW) を付与。本INGEST は索引化のみ (案C)。本文の精読・要約は各論文を個別に処理する際に行う。Motoki が Langar 論文に着手する際、まず本ページの HIGH エントリ 8件を読むのが推奨ルート。"
date_created: 2026-05-21
date_modified: 2026-05-21
type: source
tags: [research, sikh-studies, religion, langar, index, meta-source]
sources: []
explored: false
confidence: low
---

# Motoki 2026: Sikh Studies 一次資料 索引

## なぜ「索引のみ」モードか

raw/papers/ には Sikh 関連の書籍・論文 PDF が **29件** 蓄積されている。これは [[motoki-2026-research-ideas-hiphop-langar]] における「Sikh 教 Langar をフリーライダー可能な社会的ジレンマとして分析する論文」の一次資料群。

全件を通常の INGEST フローで処理すると以下のコストが発生する:

- 通史書 (Khushwant Singh、H.R. Gupta、Macauliffe 等) は1冊 数百ページ
- テキスト抽出版 (`.txt`) が0件、OCR またはバイナリ抽出から開始
- 推定30-60時間の処理時間 + API コスト

Motoki が Langar 論文に必要な範囲は限定される (Langar 制度史 + 共食/贈与/無償提供 のフリーライダー問題 = 5-10冊の精読で足りる)。そこで本INGEST は **索引化のみ** にとどめ、各論文の本格 INGEST は Langar 論文プロジェクトを起動する時点で **HIGH 関連度のエントリから順に** 進める設計。

## 凡例

- **関連度**: Langar 論文に対する有用度の推定
  - **HIGH**: Langar 制度・Sewa 奉仕労働・Sikh 共同体規範の核心に触れる
  - **MEDIUM**: Sikh 教義・歴史・diaspora の文脈として Langar 分析を補強する
  - **LOW**: Sikh 識別・政治・健康・言語など、Langar 直接の素材ではないが背景知識として有用
- **形式**: PDF (image-only / text-extractable), DOCX, RTF, DOC
- **状態**: 全件 `raw/papers/` に未処理 (`.txt` 抽出無し)

## カタログ

### A. 通史・歴史 (General History) — 7件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `A History of the Sikhs ii Khushwant S..pdf` | Khushwant Singh, *A History of the Sikhs Vol. II: 1839-2004* | Sikh 通史の標準 2巻本の Vol.2。1849 年シク王国併合以降、Akali 運動、印パ分離、Khalistan 運動まで。 | MEDIUM |
| `A Short History.of Sikhs Ganda S. Teja Singh.pdf` | Teja Singh & Ganda Singh, *A Short History of the Sikhs* (1950) | 英文単巻 Sikh 史の古典。Punjabi 学者による内部視点。 | MEDIUM |
| `Heritage_of_Sikhs__-_Harbans_Singh.pdf` | Harbans Singh, *The Heritage of the Sikhs* (1964/1983) | 簡潔な学術概説書。Patiala 大学 Sikh 学長を務めた著者。 | MEDIUM |
| `History of the Sikhs-H R Gupta.pdf` | Hari Ram Gupta, *History of the Sikhs* 多巻 (1978-1991) | 学術的詳細度が最も高い多巻通史。GurusからRanjit Singh以降まで。 | MEDIUM |
| `Macauliffe vol 1.pdf` | M.A. Macauliffe, *The Sikh Religion: Its Gurus, Sacred Writings and Authors* Vol.1 (1909, Oxford) | 植民地期 6巻本の Vol.1。Guru Nanak の生涯と教えを原典翻訳付きで詳述。Langar 制度の起源記述あり (HIGH 候補だが分散しているため Vol.1 のみは MEDIUM)。 | MEDIUM |
| `dynamincs-jagjit singh.pdf` *(ファイル名 typo)* | Jagjit Singh, *The Sikh Revolution* / *Dynamics of Sikh Revolution* (1981) | Sikh 教の社会革命的性格を強調する内部視点の歴史哲学書。共同体形成 (Sangat / Pangat / Langar) の歴史社会学的意義に章を割く可能性 → 要確認。 | **HIGH** (推定) |
| `gurdwara reform movement.pdf` | (不詳, おそらく1920s Akali Movement / SGPC 形成史) | Sikh Gurdwara Act (1925) と SGPC (Shiromani Gurdwara Parbandhak Committee) 形成過程。Langar 運営の制度的基盤を理解する素材。 | **HIGH** |

### B. 教義・宗教書・参考 (Religious Doctrine & Reference) — 6件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `A_Popular_Dictionary_of_Sikhism.pdf` | W. Owen Cole, *A Popular Dictionary of Sikhism* (Curzon Press) | Sikh 用語辞典。Langar / Sewa / Sangat / Pangat 等の用語定義に最短ルート。 | **HIGH** |
| `essentials of sikhism-daljeet singh.pdf` | Daljeet Singh, *Essentials of Sikhism* (1994, Singh Brothers) | 内部視点の体系的教義書。「平等主義の実践としての Langar」の位置づけが論じられる可能性大。 | **HIGH** |
| `Selections_from_the_sacred_writings_of_the_sikhs.pdf` | (不詳) Guru Granth Sahib の英訳抜粋集 | Sikh 聖典の英訳選集。Sewa / Langar の理念的根拠となる shabad (聖句) を引用する際の一次資料。 | MEDIUM |
| `Cole and Sambhi.rtf` | W. Owen Cole & Piara Singh Sambhi, *The Sikhs: Their Religious Beliefs and Practices* (1978, Routledge) | 英国 Sikh 学の標準入門書。Cole は西側、Sambhi は内部視点の共著。 | MEDIUM |
| `Fundamental_Issues_in SikhStudies-Dr Kharak S. Mann.pdf` | Kharak Singh Mann (ed.), *Fundamental Issues in Sikh Studies* | 学術論集。Sikh 研究の方法論・歴史記述・教義解釈をめぐる現代的論点。 | MEDIUM |
| `WHO IS A SIKH.PDF` | W.H. McLeod, *Who Is a Sikh? The Problem of Sikh Identity* (1989, Oxford) | Sikh アイデンティティ定義をめぐる古典的論争 (McLeod 派 vs 伝統派)。 | LOW |

### C. Guru 個別研究 (Individual Guru Studies) — 4件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `Guru Nanaks Impact On History.pdf` | (不詳) Guru Nanak 焦点 | Sikh 教祖 Guru Nanak (1469-1539) の歴史的影響。Langar 制度の創始者として最重要。 | **HIGH** |
| `GuruNarakandSikhReligion-By Dr. Kirpal Singh.doc` | Kirpal Singh, *Guru Nanak and Sikh Religion* | Punjabi 学者による Guru Nanak の宗教思想分析。 | **HIGH** |
| `Guru Gobind Singh at Nanded.pdf` | (不詳) Guru Gobind Singh の Nanded 滞在 | 10代目 Guru Gobind Singh (1666-1708) の最晩年 (Maharashtra 州 Nanded での晩年と暗殺)。Khalsa 創設後の Langar 制度の発展を含む可能性。 | MEDIUM |
| `Guru Gobind Singh impact Society Talib.pdf` | Gurbachan Singh Talib, *Impact of Guru Gobind Singh on Indian Society* (1966) | Khalsa 創設 (1699) と Sikh 共同体の軍事的・社会的変容。Langar の規模拡大の歴史的背景。 | MEDIUM |

### D. アイデンティティ・政治 (Identity & Politics) — 7件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `Ham Hindu Nahin--Arya-Sikh Relations, 1877-1905 by Kenneth Jones.pdf` | Kenneth W. Jones, *"Ham Hindu Nahin": Arya-Sikh Relations 1877-1905* | 19世紀末 Arya Samaj 運動と Sikh アイデンティティ分化。 | LOW |
| `THE CONSTRUCTION OF RELIGIOUS.PDF` | Harjot Oberoi, *The Construction of Religious Boundaries: Culture, Identity, and Diversity in the Sikh Tradition* (1994, Chicago) | **学術的重要書**。19世紀 Singh Sabha 改革運動による Sikh / Hindu 境界画定の歴史人類学。Langar が共同体境界画定の装置として機能した側面を扱う可能性。 | MEDIUM |
| `Formation of Early Sikh Identity.docx` | (不詳) | 初期 Sikh アイデンティティ形成研究。Sangat (会衆) / Langar (共食) が共同体形成装置として論じられる可能性。 | **HIGH** |
| `Unsettling Sikh and Muslim conflict mistaken identities forced conversions and postcolonial formations.pdf` | (不詳, ポストコロニアル分析) | Sikh-Muslim 紛争と強制改宗の言説分析。 | LOW |
| `SinghHarpreet2016PhD.pdf` | Harpreet Singh (2016) PhD 博士論文 | 学位論文。テーマ要確認。 | LOW (推定) |
| `6- PC Abdul Majeed_52-1-15.pdf` | Abdul Majeed, *Democracy and Minorities in India: The Sikh Community* | インド民主主義下の Sikh 少数派の政治・社会的位置。NCM (National Commission for Minorities) との関係。 | LOW |
| `Studies_in_Inequality_and_Social_Justice.pdf` | (不詳 — 24MB image-only PDF、テキスト抽出不可、OCR 要) | 内容未確認。Sikh 関連かどうかも未確認 → 別途検証必要 (本ページでは仮配置)。 | (未確認) |

### E. Diaspora 研究 — 2件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `Sikh Diaspora theory agency and experience edited by Michael Hawley.pdf` | Michael Hawley (ed.), *Sikh Diaspora: Theory, Agency, and Experience* (2013, Brill) | Sikh ディアスポラ研究の論集。世界各地の Sikh コミュニティが Gurdwara / Langar を通じて diaspora アイデンティティを維持する事例を含む可能性。 | **HIGH** |
| `div-class-title-southeast-asia-sikhs-in-southeast-asia-...pdf` | Shamsul A.B. & Arunajeet Kaur (eds.), *Sikhs in Southeast Asia: Negotiating an Identity* (2011, ISEAS) | ⭐**Motoki の所在地に直結する重要書**。マレーシア・シンガポール・タイ・インドネシアの Sikh コミュニティの歴史と現状。Malaysia の Gurdwara Sahib Petaling Jaya 等の Langar 運用の一次データ源候補。 | **HIGH** |

### F. 言語 (Language Learning) — 2件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `An Introduction to Punjabi- G. S. Mann.pdf` | Gurinder Singh Mann, *An Introduction to Punjabi* | Punjabi 言語の入門書。Guru Granth Sahib の原文 (Gurmukhi 文字 + Punjabi) を読む際の補助。 | LOW |
| `Punjabi Self Taught.pdf` | (不詳) Punjabi 自習書 | 同上、補助教材。 | LOW |

### G. 健康・コミュニティ研究 — 2件

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `Long term conditions self management and systems of support an exploration of health beliefs and practices within the Sikh community Birmingham UK.pdf` | (不詳, UK 公衆衛生研究) | 英国 Birmingham の Sikh コミュニティにおける慢性疾患自己管理と健康信念。Sewa (奉仕労働) と健康行動の関連が扱われる可能性。 | LOW |
| `Understanding and awareness of dementia in the Sikh community.pdf` | (不詳, UK 認知症研究) | UK Sikh コミュニティの認知症認知度。 | LOW |

### ⭐ Motoki Malaysia 文脈 1件 (再掲)

| ファイル | 推定書誌 | 1行要旨 | 関連度 |
|---|---|---|---|
| `46578-167595-1-PB.pdf` | Sarjit S. Gill, A. T. Talib & Puvaneswaran Kunasekaran, *Social Issues and Identity Threat of the Sikh Minority Community in Malaysia* (2015, *Asian Culture and History* Vol. 7 No. 2) | ⭐**Motoki 直結の最重要論文**。マレーシア在住 Sikh マイノリティのアイデンティティ脅威研究 (Universiti Putra Malaysia の研究者による)。Langar 運営を通じた共同体維持戦略への言及があれば、Motoki の Langar 論文に直接の実証データを提供する。 | **HIGH** |

## HIGH 関連度エントリ (Langar 論文 第一読書リスト) — 8件

Motoki が Langar 論文に着手する際、まず以下 8件を順に精読することを推奨:

1. **`46578-167595-1-PB.pdf`** — Gill et al. 2015 *Sikhs in Malaysia* (HIGH ★ Motoki 直結)
2. **`div-class-title-southeast-asia-sikhs-...pdf`** — Shamsul & Kaur 2011 *Sikhs in Southeast Asia* (HIGH ★ Motoki 直結)
3. **`A_Popular_Dictionary_of_Sikhism.pdf`** — Cole 用語辞典 (Langar/Sewa/Sangat 定義)
4. **`Guru Nanaks Impact On History.pdf`** — Langar 創始者 Guru Nanak
5. **`GuruNarakandSikhReligion-By Dr. Kirpal Singh.doc`** — Guru Nanak 思想分析
6. **`essentials of sikhism-daljeet singh.pdf`** — 平等主義の実践としての Langar
7. **`gurdwara reform movement.pdf`** — SGPC と Langar 制度の現代的基盤
8. **`Sikh Diaspora theory agency and experience...pdf`** — Hawley diaspora 論集

加えて MEDIUM 4件 (`Formation of Early Sikh Identity.docx`, `dynamincs-jagjit singh.pdf`, `THE CONSTRUCTION OF RELIGIOUS.PDF`, `Macauliffe vol 1.pdf`) を必要に応じて参照する。

## Concepts & Entities Mentioned

**Concepts**: [[sikhism]] (stub), [[sikh-langar]], [[gurdwara]] (stub), [[free-rider-problem]], [[social-dilemma]]
**Entities**: [[guru-nanak]] (stub), [[guru-gobind-singh]] (stub), [[motoki-watabe]]
**Cross-link to existing research projects**: [[motoki-2026-research-ideas-hiphop-langar]] (Langar 論文構想)
**Adjacent theoretical sources**: [[bowles-gintis-2011-cooperative-species-preface]] (strong reciprocity), [[yamagishi-2011-trust-evolutionary-game]] (assurance vs trust)

## Counter-arguments

- **「索引化のみ」アプローチ自体への反論**: 1行要旨は本Wikiの他 source ページ (200-500 words の要約) と比べて情報密度が低く、INGEST の本来の役割 (raw source を編纂された wiki ページに変換する) を果たしていない、と批判できる。ただし本ページは「29件中どれを精読するか」の選別装置として機能するメタソースなので、通常の source とは目的が異なる。
- **HIGH/MEDIUM/LOW 関連度評価への反論**: 評価は filename + 一般的書誌知識のみに基づく推定で、実際の本文との一致を検証していない。Macauliffe Vol.1 を MEDIUM に置いたが、Langar 創始の原典記述があれば HIGH に格上げすべき。逆に `dynamincs-jagjit singh.pdf` を HIGH と推定したが、内容次第では MEDIUM へ降格の可能性。
- **「マレーシア Sikhs」研究の量的限界**: Motoki が Malaysia 在住 Sikhs の Langar 運用を一次データ化したいなら、`46578-167595-1-PB.pdf` 1本 + 現地 Gurdwara のフィールドワークが必要。本Wiki に蓄積された文献では、マレーシア Sikhs の Langar 実践の定量データは取れない。
- **Bowles-Gintis / Yamagishi 理論への接続の必然性**: Motoki の研究案 ([[motoki-2026-research-ideas-hiphop-langar]]) は Yamagishi 信頼理論で Langar を分析するというフレーム。だが Sikh 学者から見ると、Langar は Sewa (奉仕) と Pangat (共食座) の組み合わせとしてシク神学内で完結的に説明されており、社会的ジレンマ理論を持ち込む必然性が説明されていない。理論の押し付けにならない設計が必要。

## Data gaps

- 29件のうち各論文の **本文精読** は未着手。1行要旨は推定。本格INGEST は別タスク。
- `Studies_in_Inequality_and_Social_Justice.pdf` (24MB, image-only) は OCR 未実施 — 内容と Sikh 関連性が未確認。
- `SinghHarpreet2016PhD.pdf` のテーマが未確認 (PhD thesis の正確な題目不詳)。
- 29件中 **画像 PDF (OCR 必要)** が何件あるかが未集計 — テキスト抽出可能性の事前確認が必要。
- マレーシア・シンガポール・タイ等の現地 Gurdwara 訪問調査 / インタビューデータ無し (一次データは現時点で文献のみ)。
- Sikh コミュニティ規模・分布・経済階層の **統計データ** が無い (Pew Research / Indian Census / Malaysian Census 等の数字を別途取得する必要)。
- Langar 運営の **量的経済データ** (1日の提供食数、年間予算、無償労働時間、寄付額) は文献から取得困難 — フィールドワーク必須。
- Yamagishi の trust 実験を Sikh コミュニティで再現する場合の **実験倫理審査** (Sunway IRB) の確認未着手。
