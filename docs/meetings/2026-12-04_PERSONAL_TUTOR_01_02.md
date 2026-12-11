# English Grammar A1｜個人導師 01／02 正式會議紀錄 V1.0

紀錄日期：2026-12-04（Asia/Taipei）。本檔取代 V0.1 的部分來源紀錄；原版本由 Git 歷史保留。僅記錄決策、研究依據、候選、缺陷、實作及驗收，不另立教材 authority 或變更治理契約。

## 0. 原始來源與稽核範圍

| 來源代號 | 檔名 | 頁數 | SHA256 |
| --- | --- | ---: | --- |
| S01 | 個人導師_01.pdf | 144 | 5ac60abd02af87cb6f22d86fea475a03dd55f23190962829a1aa5fb6339d3657 |
| S02 | 個人導師_02.pdf | 23 | c93e47ad9cf9203b7ea268e04626bce9cbdd3e02fed9338cf5da4787105623f3 |

兩份 PDF 全部 167 頁文字層可讀，按頁萃取；PDF 本身為對話匯出，不能證明匯出之外的隱藏／刪除訊息也存在。原始 PDF 保存在專案來源，不提交 GitHub。時間以 PDF 頁首匯出日期與可核實 GitHub 時間為準；不把匯出時間當成每輪會議時間。以下 S01:p23 表示 PDF 01 第23頁。研究結果、歷史工具操作及 QA 數字依對話記載，非本輪重新實驗；對外研究全文未重新查核，PR 狀態另外 live readback。已補足 V0.1 的來源缺口，SOURCE_COVERAGE=ALL_SUPPLIED_PDF_PAGES；不是外部成效驗證。

狀態詞：APPROVED（使用者明確授權）；PROPOSED（AI 提案／下一輪安排）；PILOT（試行候選）；REJECTED/SUPERSEDED（被權威或驗收推翻）；COMMITTED（工作分支）；MERGED/CLOSED（歷史正式合併與相應驗收）；PENDING（待驗）。「下一輪」指續行當前工作，不等同核准所有示例、所有後續提案、人工驗收或發布。

本輪 task：Meeting Register V1.0；scope/allowed files：本 Markdown；forbidden：教材、authority、validator、renderer、PR741、其他單元；generated/private artifacts 不入庫；runtime/promotion impact NONE；stop：來源頁碼與決策狀態明確、GitHub 文件回讀一致；研究驗證及教材發布仍留原任務。維持既有 [Task Expansion Control Policy](../governance/PROJECT_TASK_EXPANSION_CONTROL_POLICY.md)。

## 1. 個人導師_01：教學總綱、研究及教材修訂歷程

### 1.1 原 V0.1 六項識別碼（保留並補來源）

| ID | 事項 | 決策／結果 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-01 | 教學總綱 | 有教育研究依據、CEFR／Cambridge、明確順序及可驗證成果。AI 為導師及研究／開發／診斷輔助者；限制無依據修改，不禁止有依據改進。 | APPROVED，既有專案總綱 | S01:p11,p23–28 |
| PT01-02 | GPT-6.2 常設授權 | 先核准 Unit05 96 題，後明確擴為 Unit01–24。保留 GPT-5.6 歷史；受影響 model pin 逐里程碑遷移，不可冒用舊證據；非自動 admission。 | APPROVED／PR740 MERGED | S01:p100–107,118 |
| PT01-03 | Unit01 Canonical23 | 23個 PF04 位置／18 item IDs／14 distinct 原題幹；PF05 0；移除直接目標冠詞提示而保留語境、選項、scoring、selection。 | COMMITTED | S01:p132–140 |
| PT01-04 | 初次 CI | head c7c1fd006bac47233a9d6209438ca57c12391d99；CI 46834886682 401/401。 | 歷史 PASS，非最新 head | S01:p143–144 |
| PT01-05 | 初次成品檢查 | 23/23 修訂、217/217 不變、12 HTML+12 PDF、240 題、39頁；5份重印、7份原檔，18頁視覺抽查；以原結案 HTML 精確 projection，非正式完整 renderer／人工發布。 | 歷史成品 PASS，正式路徑待驗 | S01:p141–144 |
| PT01-06 | 原始對話補錄 | V0.1 缺 S01 原文的問題，本輪已收到兩份 PDF 並讀取全頁。 | SOURCE GAP RESOLVED（限匯出範圍） | S01:p1–144；S02:p1–23 |

### 1.2 從個人導師到研究導向標準化課程

| ID | 討論／原問題 | 決策、用途及驗收邊界 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-07 | 使用者詢問無限個人導師；要求規劃 Unit01–24 | 診斷→教學→獨立作答→錯因／補救／重測→遷移／延後複習→更新狀態。English Learning DB 為正式知識與教材來源；AI 導師不是另造課程，持久 learner state 仍需串接。產品功能敘述僅為歷史對話，不作當前產品規格。 | 使用者需求／AI 架構提案 | S01:p1–5 |
| PT01-08 | 共同教材組織 | 12項教學功能：Pre-Learning、Vocabulary、Morphology、Chunks、Grammar、Sentence Patterns、Sentence Practice、Reading、Speaking、Listening、Writing、Assessment。沿用 Q01–Q10、Drill、Forms、既有資產，不是12套資料庫。U01 Articles、U02 Regular Plural、U03 Subject Pronouns、U04 Place Prepositions、U05 BE、U24 Present Simple Yes/No；U06–23 正式順序需回讀，禁止猜測。 | PROPOSED／既有 authority KEEP | S01:p6–10 |
| PT01-09 | 使用者指出個人化過多、需有依據；原固定每 Unit 10 Lessons（240課）無充分研究支持 | 取消固定課數；標準化課程先於適性調整，螺旋累積且先備技能控制。允許同難度選題、提示、弱點練習量、複習時間、生活情境；不得任意改核心順序、目標、等級及評量標準。 | 使用者明確要求；固定10課 SUPERSEDED | S01:p7–8,11,19–22 |
| PT01-10 | Four Strands 與四技能容易混淆 | Nation 四軌：Meaning-focused Input、Meaning-focused Output、Language-focused Learning、Fluency Development；整體大致平衡，非每堂精確25%。Reading/Listening/Current360；Spoken360/Writing/互動；Pre-Learning/Pattern360/QB；Drill/重述/重複閱讀口說。skill 標籤、句數、題數均不等同實際教學功能或時間。 | 研究導向採用方案；效果待試教 | S01:p11–13,29–37,67 |
| PT01-11 | Lesson 流程與精熟證據 | 八階段 Retrieval Practice、Meaningful Input、Explicit Instruction、Guided Practice、Independent Production、Communicative Task、Corrective Feedback、Delayed Retrieval，可跨課完成；M1 Recognition、M2 Controlled Production、M3 Independent Production、M4 Transfer、M5 Retention 為專案提案，非 CEFR 五級，需對齊既有 Mastery Gate。 | PROPOSED／不新建分級 authority | S01:p19–22 |
| PT01-12 | AI 主動研究與修改 | 五角色 Researcher／Curriculum Designer／Content Developer／Tutor／Evaluator；E1教育研究、E2官方標準、E3語言學權威、E4教材語料、E5學習證據，非高低排名。六問 Problem、Evidence、Applicability、Modification、Validation、Impact；設計—實施—分析—修訂，證據與 Gate 後入庫。 | 總綱 APPROVED；分類為執行框架提案 | S01:p23–28,105–106 |
| PT01-13 | 教材與評量分離 | 共用語言資產；Instructional Materials 用於講解、短文、對話、口語互動、流暢度及引導；Assessment Materials 用於 QB、Forms、Quiz、獨立與延後測驗。控制產出可限定句型，開放產出須依題意/語法接受合理變體；測試先記無提示答案再回饋。 | PROPOSED；不得把教材當考卷反覆作答 | S01:p32–37,54–56 |
| PT01-14 | 各 Unit 改善方向初評 | U01 冠詞指涉與實物描述（first mention→known reference 是初階常見模式，非無例外規則）；U02 數量/購物/複數；U03 說話者聽話者角色；U04 實際空間/資訊差；U05 主詞+BE+NP/AP/place、肯否、多句及自主表達。原資產 KEEP，U06–24 承接已驗證方法。 | 初評／候選，非全部已驗收 | S01:p13–22,26–28,34–35 |

### 1.3 研究來源登錄（歷史對話來源，非本輪重新驗證）

| ID | 原討論中的來源 | 用途／限制 | 原文 |
| --- | --- | --- | --- |
| R01 | [Nation (2007), The Four Strands](https://doi.org/10.2167/illt039.0) | 課程四軌均衡，不規定每堂精確比例 | S01:p11–12,21,29 |
| R02 | [Spada & Tomita (2010)](https://doi.org/10.1111/j.1467-9922.2010.00562.x) | 明確/隱性文法教學統合分析；對話記載41項研究，支持保留明確講解 | S01:p11,21,29 |
| R03 | [Lyster & Saito (2010)](https://doi.org/10.1017/S0272263109990520) | 口語修正性回饋；歷史記載15研究/827人，逐級提示及自我修正為專案試行 | S01:p11,21,29,47,56 |
| R04 | [Kim & Webb (2022)](https://doi.org/10.1111/lang.12479) | 間隔練習；不把 Day7/14 當唯一研究規定 | S01:p12,21,30,48–49,56 |
| R05 | [IES (2007) Practice Guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) | 教學與學習安排；非固定課數證明 | S01:p11,21 |
| R06 | [Council of Europe CEFR Descriptors](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search) | 能力目標與評量，不是單一教學法 | S01:p12,21,30 |
| R07 | [Cambridge Pre-A1 Starters](https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/preparation/) | 兒童活動與能力參考 | S01:p21,29 |
| R08 | [Cambridge A1 Movers](https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/preparation/) | 圖片、聽力、描述、個人問題及差異比較對標 | S01:p21,29,47,72 |
| R09 | 2023 年 5–12歲 L2 multi-word units 系統性回顧 | 對話記載2233筆搜尋、2研究納入；證據不足以推出大量 Chunks 背誦必然提升口說。完整書目/DOI 尚未在 PDF 明示。 | S01:p29–30 |
| R10 | Kim & Eslami (2026)，兒童任務型教學研究 | 對話記載16研究、12報告正面結果，多集中詞彙；支持簡單生活任務試行，完整書目待核 | S01:p29 |
| R11 | van de Pol, Volman & Beishuizen (2010) 教學鷹架回顧 | Contingency、Fading、Transfer of Responsibility；不等於所有年齡/課程一樣有效。PDF 未明示完整 DOI。 | S01:p70 |
| R12 | EGP、EVP、NGSL/SFI、YLE、KET99／four-skill SRT、RAZ A–W、Global Chunks、既有360 | 語言範圍、語料與教材實例，不代替教學效果研究；遵守 canonical authority | S01:p10,24,26 |
| R13 | Focus on Form、Design-Based Research、Lexical Approach、Formulaic Language、Sentence Combining、Mastery Learning／Formative Assessment | 研究方向／概念，不冒稱已找到特定論文、已證明最有效或已批准實作 | S01:p2,11,25–26 |

R01–08 連結直接取自 S01 第21頁 PDF 超連結（去除追蹤參數）；其餘只記實際可定位的書目，待相關實質修訂時再核原文，不因補會議紀錄新增研究任務。

### 1.4 Unit02 實際教材分析與 Pilot V1

| ID | 發現與執行 | 結果／驗收邊界 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-15 | R01＋R02：Q01/Q06/Q09/Q10 原工作包 | 162核心名詞、3726句、1730 approved QB；16×40=640。Reading256/Writing384，Listening/Speaking0（僅 Forms）；256選擇/384文字輸入；10 families各64（Recognition、Meaning Discrimination、Form Selection、Morphology Construction、Error Detection、Error Correction、Context Gap、U01/U02 Integration、Productive Response、Transfer）。72個不同句子直接綁128個位置（72/3726=1.93%），不能推論未綁資產無價值。 | 歷史量化檢查 | S01:p14,29–34 |
| PT01-16 | 固定答案與假遷移 | PRODUCTIVE_RESPONSE horse 題只接受 I can see two horses.，NORMALIZED_TEXT 不證明接受合理 I have...；TRANSFER boy 題提供 word cue＋指定意思，只證明受控遷移。開放題需語意/文法/任務評分，圖／實物新情境驗證自主溝通；原題可保留。 | 缺陷證據／評分改善提案 | S01:p32–33 |
| PT01-17 | Pilot 課程目標 | KP009 two 先備；KP014 plain -s、KP013 number+plural、KP011 adjective+plural、KP012 number+adjective+plural。僅 PLAIN_S_ONLY，不提前 -es/-ies/-ves/-oes 或 irregular。三課 A One and Many、B Describe and Count、C See Have and Ask；各30分鐘，四軌7/8/8/7分鐘試行，教學與測驗時間分離。重用 Q06 ID；I have/I like/I don't like/Can I have 為新增正式 patterns，I can see 為U01繼承；like/don't like 加入 Lesson C 但未納主要評量。 | PILOT／非唯一課程順序或課時 | S01:p38–54 |
| PT01-18 | 活動與評分 | 實物／圖片辨識、明確詞形教學、數量顏色描述、逐步提示撤除、熟悉物品三輪流暢練習（不加新單字、不為速度犧牲準確）、雙方清單分開資訊差；Can I have... 不擅自新增 Q08 功能；先無提示獨立作答，再以等待→數量提示→錯誤重述→示範→完整重說。 | PILOT | S01:p41–47 |
| PT01-19 | Pilot 評量交付 | Day0前測、Day1–3 A/B/C、Day4後測、Day7/14延後；4套24題，共96；四KP各4+Speaking4+Writing4；先口說寫作，後文法防洩漏。Meaning/Quantity/Morphology/Word Order/Sentence Completeness/Independence/Other Errors，記提示、正確、任務；接受合理不同答案，超單元目標另標。原教材與修訂版相近時間難度比較；單一學生結果不能泛化。 | PILOT，結構 PASS、實際等值／成效未驗 | S01:p48–57 |
| PT01-20 | KP012 資產廣度不足 | 3726句中符合KP012核心NP僅5種：two red/new/old books、two blue/small bags；僅book/bag。96評量中71有Q06完整對應、25重組候選；96/96可追溯、16種KP012片語、16個教案原句；Teacher Guide、Answer Key、assessment_items JSON/CSV、Learning Record、QA；新組合未正式Q06 admitted。QuestionBank不變；Pilot V1交付而非 canonical admission、未試教／人工列印驗收，不再擴增工程。 | PILOT STRUCTURAL QA PASS；admission/learner effect PENDING | S01:p51–58 |

### 1.5 其他單元教材 Gap Audit

| ID | 原文發現 | 改善及邊界 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-21 | Unit01 3805 capability index / 474 bindings | first mention3749、known reference39、relation90（標記重疊）；474 angles：first97、transfer35、known11、known transfer35、reference evidence24、connected12、其他260。不得把低資產標記數推成 the 題不足；舊 metadata defect 4→0 仍需驗實際PDF。 | 歷史量化，後續實際審查見PT01-03/29 | S01:p62–64 |
| PT01-22 | Unit03 七代名詞 | 保留20×40=800及 Layer1/2、Drill、R/W；歷史 you/we/it 覆蓋缺陷，修次數仍非功能覆蓋。I/you/we需角色交換，he/she/it/they需自然指涉；先情境對象再代名詞，避免強制平均。最終 Layer全文尚缺，角色轉換是待查候選。 | DEFERRED／待正式回讀 | S01:p15–17,64–65 |
| PT01-23 | Unit04 空間資訊 | 累積 in/near/on/at；新 inside/under/behind/between；next to/in front of 為支援語言，不能升格目標。Listen/read and locate、describe、place objects、information gap；三套360 KEEP，不新增第四套，缺少才補。 | DEFERRED／待最終教材核對 | S01:p17–18,65–67 |
| PT01-24 | Unit05 實際816題與360 | Current/Spoken/Pattern各360/60頁，共同episode，非1080獨立情境；Practice816/330頁。Grammar400、R&Use240、Writing128（80單句＋48短訊息）、Speaking48、Listening0（僅PDF）；Speaking 48僅3種 prompt（18/18/12），Writing後階仍提供整句。保留Q001–720、Core480、Reader360；僅Q721–816修96，優先於待查U01/U03/U04；使用同一episode輸入/對話/句型/產出，不重做素材。 | 缺陷確認／bounded FullFix | S01:p58–69 |

### 1.6 Unit05 Canonical96：候選失敗、權威修正及正式結案

| ID | 歷史階段 | 決策與證據 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT01-25 | R1/R2 離線候選 | 48W+48S，五階段12/12/12/6/6各技能；Writing對Current360 48/48，提問字串48/48 unique、retention配對12/12；R2修27題、93 fact cards、七代名詞6/7→7/7，仍需查 she/we/they廣度。四類產出 Guided、Source-based、Fact-supported、Free；中文fact card不等於free，unseen需曝光紀錄、retention需間隔/同提示；共同0–2×4 rubric（Meaning/BE/Polarity-Complement/Organization）為試行，非Cambridge official。不可把句數、唯一性、同模型初審當能力。 | 離線候選，後續部分 SUPERSEDED | S01:p69–83 |
| PT01-26 | R2正式權威比對 FAIL | 正式 main d49ff9b4181589c42f01230f0152f49f56378241；讀Q01/02/03/05/09、FAR3、FAR7、PDF816、closeout。完整1632（Core480＋KET text336＋media336＋dictation480），可執行816 text-first。W episode48/48、S0/48，R2把48 Personal Interview改成45 scene descriptions+3 personal；破壞 ORAL_PERSONAL_INFORMATION_EXCHANGE_AND_EXTENDED_PERSONAL_RESPONSE；Q02 123候選=106 approved+8 review+9 blocked，open blocked A2/ready review；來源存在不等於主動目標核准。FAR3要求GPT-5.6，不可冒填。R2拒絕入庫、原教材保留。 | REJECTED／根因確認 | S01:p83–89 |
| PT01-27 | Canonical96 conformance及Renderer preflight | 恢復96/96 Practice/Episode/Task Family、48/48 personal interview、輸出長度18×1句/18×2句/12×3–4句；W學生cue與教師source_fact分離、Guided/Reduced CUES24，後三階 HIDDEN24但保留原文及Final Version48。Q725、727、739、751、752、758、759、760檢查重複/blocked詞彙/指涉及來源。Renderer原 row.get(source_fact)洩漏；分支7a67057d6644decc3a49727a9e5bdaa320687b45，既有renderer+test兩檔；cue isolation/hidden/fail-closed(8異常)/legacy compatibility。僅結構候選不宣告正式入庫。 | COMMITTED preflight／後續正式review | S01:p89–99 |
| PT01-28 | 正式模型授權及Canonical96內容提交 | 使用者明確 p100 核准GPT-6.2 Unit05，p103 核准全部Unit01–24。PR739 model successor 98abec19b13c；五審 Semantic/Pedagogical/Source Grounding/Scope/Answerability，內容SHA綁定，改內容即舊PASS失效；防未授權、超範圍、身分漂移、缺證據、舊hash、自動入庫或Python編寫。PR740 修改 AGENTS.md 及既有治理；Authorization ID A1FS-V1-U01-U24-GPT62-OPERATOR-20261202。先 e3c4f2ed6840dd0214a2ef5a27e4df0538544caf 60題(12W+48S)，再5111f1c4f26f768134d4210bcf557b89d5c23c93補36W；KET672=96 changed+576 unchanged、identity drift0、48 unique prompts。W保留Final Version和來源，非完全自由寫作；同模型編寫覆核非獨立評分，詞義全量未驗。 | APPROVED／正式提交 | S01:p100–117 |
| PT01-30 | PDF816真實生成、驗收、CI FAIL再FullFix | PR740 merge e2ecbcabb6c19ce74147440dd6b74ecf080a4df4；一次性PDF workflow46822472313，分支commit45e49b5bfa72e670ca73dc9c5bc46c5bb3a48996不合併。學生330頁、教師42頁，816/816各自唯一、hash/blob相符、文字邊界0、13頁視覺抽樣8+5（非372頁人工全查）；提交30ba81564e0d50189d5d69437fd7e1b343f8e3ad。CI46823674555 178PASS/1FAIL，頁數 regex double escape 把330算0，非教材錯；只改test，/Page算、/Pages及/PageLabel不算，PyMuPDF交叉330/42，commit ee41f92f26e7223fb5921d8826ad016bfbffe730。CI46827003649 180/180 PASS。 | 歷史 FAIL 已修；PDF不重生 | S01:p118–128 |
| PT01-31 | Unit05正式結案 | PR739 squash merge d80a68d8dc3155acab96e8f6ec5cb02e815b8f03，96/96、576保留、2PDF、Reader360 KEEP、A2 locked；postmerge CI46831406471 180/180 SUCCESS，文字修訂 CLOSED；原816影音延後維持；不宣告學生學習成效、獨立人工review、真實retention。回Unit01–04後依正式順序延伸。 | MERGED/CLOSED（文字修訂） | S01:p128–132 |
| PT01-29 | Unit01正式審查與Canonical23 root cause | Runtime474 R192/W195/S87 practice-only/L0；12×20=240 R96/W96/S48。Writing96=25重組+14NP+15第二指涉+10改錯+21單句+11雙句，32完整句，符合階段而KEEP。S48按8/16/12/12由完成念出到雙句；末階段是否測同一物指涉待逐題檢查，不強制全部。23/96(23.96%) R直接顯示目標冠詞，R2R1 context restoration重新加回；Form02 Q06 Bedroom/tree不一致保守用 First mention: ___ cat.；遮答案仍不足，全部明示 first mention／first reply，PF05保留必要前文。原D0 manifest人工PENDING與歷史closeout12PASS差異待核，不宣告錯誤；僅印刷路徑，非全面runtime審查。 | COMMITTED／本機成品驗收歷史PASS，最終待驗 | S01:p132–144 |

## 2. 個人導師_02：正式 renderer 與驗收失敗閉環

| ID | 原始要求／歷史步驟 | 決策、結果及證據 | 狀態 | 原文 |
| --- | --- | --- | --- | --- |
| PT02-01 | Review ZIP（S01交握） | 12/12 HTML/PDF、240題、39頁；23/23指定修訂；本機成品用凍結HTML+精確projection，不是fresh selector或完整renderer。V0.1引用的738/738屬歷史comment數字，未重新逐欄獨立核驗，不作新PASS。 | 歷史成品PASS | S01:p141–144；S02:p1 |
| PT02-02 | 使用者指定 Drive 自行查 | 原D0 ZIP、Final474、Full3805、compat replay及語言資產；搜尋檔名未找到R4 ZIP，先判定缺件。後續更正：真正輸入為R4 JSON，不要求獨立ZIP；兩條路原R4或SQLite→R4→U18G。 | SEARCH PARTIAL／後續更正 | S02:p1–4 |
| PT02-03 | 下載解開原D0 | D0 2,402,314 bytes CRC/SHA一致，內含R4 260350B、SQLite3969024B、approved293308B、candidate292847B、reconciliation4128B、manifest16361B、12+12教材。R4 12form/48scene/240，semantic E2E及cross-layer各12/12；SQLite integrity OK、474/240、前後hash同。23/23與selected item、correct_answer/accepted_texts及options一致；217/217 HTML/PDF文字，7PDF byte-identical。不要把歷史R4當新selector proof。 | RECOVERY／COMPARISON PASS | S02:p4–7 |
| PT02-04 | 正式renderer執行 | ChatGPT Git clone DNS blocker；GitHub connector可讀源但未完整執行。Windows ZIP 19檔1.82MB，Git/Python/Chrome-Edge，獨立venv，RUN_WINDOWS.bat，回傳result；原始R4不重建runtime。前置/語法/比較器PASS不代表Windows完成。 | 轉本機；歷史阻礙 | S02:p7–10 |
| PT02-05 | 使用者回傳結果，要求檢查 | U01_Canonical23_ExactHead_Result_20261202_162351_343093.zip；head c7c1fd0、R4/PDF hash、CRLF-normalized manifest一致；exit0、12/12 HTML/PDF、39頁、machine12/12、23/23；真正parity FAIL：214/217、237/240 PDF文字、0/12完整HTML。 | 歷史FAIL | S02:p10–11 |
| PT02-06 | 差異與暫存修復 | F01 Q05/Q10/Q15 extra apple/bed/cat Examples；12 HTML缺last-scene CSS，F01/02最後頁僅Q20、F03 Q19–20，原均Q16–20；F04–12分頁同。暫存移除3例與恢復CSS、LF後12/12HTML；非正式程式/PDF重驗。初步提議直接改R1，後續改用既有wrapper。 | 根因症狀定位；scratch PASS | S02:p11–14 |
| PT02-07 | 更深根因／推翻初步修法 | PR519已具跨題答案提示sanitizer與CSS；舊BAT錯呼bare R1，繞過R2R1→R1B-R1。修入口，不重複造renderer。 | ROOT CAUSE CONFIRMED；初步重寫方案 SUPERSEDED | S02:p14–15 |
| PT02-08 | 正式入口修復 | PR741 head9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4，1commit/2檔/2回歸，--canonical23-accepted-replay限定原R4 SHA，保留database/fresh selector模式；Q05/10/15既有防洩漏、Q20合法Example、12formCSS、23題不變。 | COMMITTED；後續CI403 PASS | S02:p15–17,20 |
| PT02-09 | 新Windows包及最終gate | U01_Canonical23_Windows_Reacceptance_R2R1.zip 19檔；輸入、語法、舊缺陷偵測PASS；manifest provenance與逐頁題號新增gate，不只39頁。新版實際結果未回傳；待CI後執行RUN_WINDOWS.bat，不重複舊BAT。 | PENDING_OPERATOR_RESULT | S02:p16–18 |
| PT02-10 | 使用者要求兩對話會議紀錄 | V0.1 PR742曾僅24條及PARTIAL_SOURCE_COVERAGE；要求教育研究、需求、AI提案、核准、失敗及驗收，分離教材PR。兩個教材ZIP非對話；本輪收到167頁PDF，已補來源，維持同檔/同PR並保留歷史。 | 本輪文件完成；待使用者review | S02:p18–23；本次PDF上傳 |

原始 D0 ZIP SHA256 95a4dc57e78936809103a19f868399e910d26b7709bfcd553cbb78d3d47aae50；R4 bbef3d8aa0960f9c6db370e2f1733377cc04be988bb1977fa6504c8b2fb52db7；Review ZIP 7faf321af0cea0cec91dd257fc0c989910c4a3b454be4cdf750841878bdbc03a。私人資料不提交。

## 3. 跨單元改善登錄（PT-G01–08 原ID保留）

此表不是新全域機器契約。已有使用者總綱/正式治理按原核准執行；其他為已知問題的驗收經驗或候選，須在其單元里程碑依據、scope、回歸、CI驗證後採用。

| ID | 改善原則 | 可量化驗收／狀態 | 原文 |
| --- | --- | --- | --- |
| PT-G01 | 優先保留已驗教材，只修有依據缺陷 | Problem/Evidence/Applicability/Modification/Validation/Impact；原ID與未修訂位置不變；既有總綱 | S01:p23–28,105–106 |
| PT-G02 | 隔離同題目標答案、保留必要語境 | first mention明確，known reference前文，答案與scoring不變；U01限定23 | S01:p137–143 |
| PT-G03 | 防跨題洩漏，保留合法示範 | 既有token sanitizer正負例；不全域移除Example | S02:p11–16 |
| PT-G04 | 完整正式生成入口 | exact head、source hash、wrapper、manifest及成品；不重造renderer | S02:p14–16 |
| PT-G05 | 頁數不等於分頁完整 | 逐頁題號、邊界、視覺樣本、hash；頁數parser正負邊界 | S01:p125–128；S02:p12,16 |
| PT-G06 | CI/機器/語意/實際教材/人工/學習效果分開 | 不以歷史PASS、重印、同模型覆核冒充新selector或獨立評量 | S01:p57,111,123,130,143；S02:p7,10–14 |
| PT-G07 | 搜尋封存包內部，先復用來源 | ZIP inventory、CRC、SHA、manifest；避免重傳/重建 | S02:p1–7 |
| PT-G08 | 累積會議紀錄、包含失敗與修正 | 穩定ID、原文頁、核准/實作/驗收分開，保留歷史 | S02:p18–23；本輪 |
| PT-G09 | 四軌不等於四技能標籤 | 實際活動目的、時間及輸入/輸出/流暢度；不硬設每課25%或10課 | S01:p11–22,30–37 |
| PT-G10 | 題量不等於覆蓋/能力 | KP組合廣度、source binding、不同教學功能及獨立使用；U02 KP012例 | S01:p33,52–57 |
| PT-G11 | 鷹架隨階段撤除 | CUES/HIDDEN、teacher fact/learner cue、Final Version；內容提示非完整答案；保留合法模仿 | S01:p69–74,85–98,113–115 |
| PT-G12 | 開放式產出與控制練習分開 | 接受合理答案，語意/詞形/語序/完整度/提示分列；保留原TaskFamily | S01:p32–33,54–56,73–81 |
| PT-G13 | 遷移與保留需真的測到能力 | Exposure記錄、實際延後間隔、等值條件、先無提示再回饋；四種產出不可混稱free | S01:p37,48–49,80–81,115 |
| PT-G14 | 不因修文法破壞任務目的、來源及詞彙 | Practice/Slot/Episode/TaskFamily、Carrier、原始語境、輸出長度；Personal Interview不替成story；R2反例 | S01:p83–95 |
| PT-G15 | 授權與實際版本審查分離 | GPT-6.2長期授權已合併；五項review、hash綁定、保留歷史、禁止Python保護內容生成及未核准發布 | S01:p100–107 |
| PT-G16 | 教學與評量同源不同用途；AI有依據主動改善 | 可測前後與保留；不因做完卷子/句子宣告精熟，不因提案而建第二系統 | S01:p23–28,34–37,67 |

## 4. GitHub 證據、狀態及交握

- [PR740 常設GPT-6.2授權](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/740) MERGED；[治理第9節](../governance/ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md)，[AGENTS](../../AGENTS.md)。
- [PR739 Unit05 Canonical96](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/739) MERGED；[PDF產出](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46822472313)、[失敗CI](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46823674555)、[修復CI](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46827003649)、[postmerge](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46831406471)。
- [PR741 Unit01](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741) OPEN DRAFT NOT_MERGED；[初次CI401](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46834886682)；[成品證據](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7338596133)、[獨立Review](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339043743)、[D0復原](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339233180)、[Windows FAIL](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7339869766)、[R2R1入口修復](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7340187905)。[PR519](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/519)歷史路徑。
- 最新 [CI46846229598](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/46846229598)：S02:p20 已記403 PASS/0 FAIL、101.43s，舊401為歷史head；本輪live PR739/740已合併、741及742仍open draft，741 head9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4。
- [PR742](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742) 文件專用；V0.1 history 7c57e4a797a8bed16b978604a34a3b414eb96807；本次更新只動本檔，無程式或教材改動。

| Unit | 當前已知狀態（截至來源末尾及PR回讀） |
| --- | --- |
| 01 | Canonical23 內容/歷史Review PASS；新R2R1 CI403 PASS；實際新輸出、最終人工核准及merge未完成。Speaking末段精確度等其餘問題不擴至本輪。 |
| 02 | Evidence-Based Pilot V1已交付結構QA；試教、難度等值、實際成效及正式admission待驗；不把25重組候選視為核准Q06。 |
| 03 | 角色轉換、七代名詞功能、最終Layer1/2待回讀；不能把歷史bug說成當前仍存在。 |
| 04 | 空間理解/資訊交換、三套360現有功能待回讀；不新增第四套。 |
| 05 | Canonical96／PDF816 文字修訂 CLOSED；Reader360/影音延後範圍不動。 |
| 06–24 | 依正式Grammar Authority與先備順序；GPT-6.2常設授權不代表已完成／自動發布。 |

頁碼覆蓋索引：S01 1–10導師/教材初案；11–22研究與重評；23–28總綱；29–38研究/Unit02量化；38–51試教；51–58交付；58–68Gap Audit；69–83 R1/R2；83–95權威拒絕及conformance；96–99 renderer；100–107模型授權；108–117正式內容；118–128真實PDF及CI缺陷；128–131合併結案；132–140 U01審查及修正；141–144成品驗收。S02 1–7資料恢復；7–10本機移交；10–14 FAIL與症狀；14–18入口FullFix；18–23會議紀錄。交界重疊頁是同頁不同對話段落，非重複計數。

ENGLISH_GRAMMAR_STATUS = DOCS_ONLY_CI_NOT_VERIFIED（本文件不涉及執行程式；不借用教材CI作文件CI）
SOURCE_COVERAGE = ALL_SUPPLIED_PDF_PAGES
LEARNER_EFFECTIVENESS = NOT_TESTED
UNIT01_NEW_RENDER_ACCEPTANCE = PENDING
A2_UNLOCKED = FALSE
NEXT_SHORT_STEP = U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge

會議紀錄的未決僅本檔review及後續追加；不另開大型研究、課綱重建或新教材任務。

## 5. 追加交握｜PT-R01｜2026-12-04｜Personal Tutor Meeting Record & Active Audit V1

- 使用者原需求：「每輪交握都要寫會議紀錄, 是否還需要稽核員的腳色來針對會議記錄來做主動式修正」；AI 提出 Developer/Recorder/Auditor、AUD01–10、權限及七步閉環，使用者回覆「下一輪」核准該有限實作。
- 決策：每個實質工作輪（含失敗、阻塞、唯讀研究）追加交握紀錄；主動比對當前範圍相關歷史與證據；有依據的紀錄錯誤可直接更正並保留修訂軌跡；本輪 blocker 走原 FullFix，不自動改正式課程或發佈。採用既有 AGENTS.md、治理第10節、本目錄，不建立平行平台。GPT-6.2 三個順序角色，同模型非獨立稽核。
- Task scope：僅上述三份 Markdown；禁止教材、renderer、資料庫、authority、機器契約及 PR741 修改；無生成物入庫、無 runtime/promotion impact。Stop：三檔精確回讀、範圍核對、決策與稽核紀錄完整。其他發現依原分類處理。
- 依據：本次對話的明確要求及續跑核准；既有治理第9節、PT01-01/02/12、PT-G01/06/08/15/16；[V1.0 固定歷史基準](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/8bcef34725b4374249ee70690cd64426085c0c87/docs/meetings/2026-12-04_PERSONAL_TUTOR_01_02.md)；[PR742](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742)。V1.0 的57條與13來源保留；PT-R01為新增工作輪ID。
- 本輪主動稽核（範圍：本次治理變更與交握紀錄，不重新驗收教材）：
  - AUD01 PASS：保留標準化/實證總綱。
  - AUD02 PASS：本輪核准範圍與第9節相容；不將過往16項提案全部轉成強制教材契約。
  - AUD03 PASS（治理依據）：引用使用者指示及既有治理；外部教學研究未重新驗證。
  - AUD04 N/A：無教材內容修改。
  - AUD05 N/A：無教學活動或評量修改，不宣告成效。
  - AUD06 PASS：適用Unit01–24的交握流程，教材規則仍需各單元驗證。
  - AUD07 PASS：重用既有三處文件與PR，不另建系統。
  - AUD08 PASS（預定範圍）：限三文件，提交後另做實際 changed-files readback。
  - AUD09 PASS（紀錄邊界）：區分歷史403 CI、未回傳R2R1成品、人工驗收；本輪不宣稱新CI或教材PASS。
  - AUD10 PASS（提交前）：新增唯一PT-R01，舊紀錄原文保留；提交後精確回讀另行證明。
- 自我稽核修正：將上一輪提案的「每輪」定義為每個實質工作輪含阻塞與唯讀，不為同輪進度訊息重複建檔；PASS/FAIL 擴充 BLOCKED/NOT_VERIFIED/N/A，防止把未查核當PASS。屬流程細化，不改使用者原授權。
- 本輪沒有發現需要變更既有核准內容的衝突；教材缺陷未重測（N/A），未新增平行開發或超範圍工作。無需新增研究任務。GitHub 寫入及回讀結果以本次 PR 實際 commit 和交握為準；不預寫未發生的 PASS。
- 既有教材主線：Unit01 新R2R1實際輸出／最終驗收合併未完成。下一步保持 U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge。治理PR742是否合併另依其實際狀態，不宣告已合併。

## 6. 追加交握｜PT-R02｜治理 CI 回讀與暫存決策

原始紀錄：[PR #742 Comment 7398375969](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742#issuecomment-7398375969)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R02｜2026-12-04｜PR742 CI readback and governance adoption
> Operator: 「下一輪」 following the approved PR742 CI readback/merge step. Scope: read-only exact-head CI and docs verification, merge only on successful required gates; no Unit01 content or code edits.
> Head 1fad98a861cae775f938bc0e5bffa7198c584ae5; PR742 OPEN DRAFT, not merged. Changed files exactly AGENTS.md, docs/governance/ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md, docs/meetings/2026-12-04_PERSONAL_TUTOR_01_02.md. Readback confirms section 10, agent rule, 57/57 distinct historical IDs and PT-R01. Blob SHAs respectively 43726547da6a6939ec1c367560bc0fa8fd56d9ba, c869ae4eb2fabd136252047cf3e16b33a91f540b, 3d525e08e09cc94b255e344d3a88d0174ab2f89c.
> Canonical Content Governance run 47244810263 completed/success; job 144745239099 logs inspected; focused regressions passed as recorded in logs. English DB CI Readback run 47244810242, job 144745239480 still in_progress; conclusion/test total/exit code not yet available. Do not bypass E4S CI gate or mark ready/merge prematurely.
> Audit GPT-6.2 (same-model, scoped): AUD01/02/03/06/07/08 PASS within documentation/authorization scope, AUD04/05 N/A no teaching change, AUD09 BLOCKED pending required CI, AUD10 PASS for historical ID check; current round persisted provisionally here, docs/meetings append PENDING. No observed approval conflict or duplicate implementation; no new scope; pedagogical defects N/A; no new correction to prior decisions. One deferred administrative item: append PT-R02 to existing meeting register at the next authorized documentation write, keeping this comment as original evidence. This interim PR record avoids changing the exact head while CI runs; it is not a waiver of the proposed section 10 or a claim of completed Markdown append. No new commit/rerun requested, no program or teaching material changed.
> AUDIT_STATUS=BLOCKED; MEETING_RECORD=PROVISIONAL_PR_COMMENT; MAINLINE_DISTANCE governance: outstanding CI and merge/main readback; NEXT_SHORT_STEP=PR742_CIReadback_And_GovernanceMerge (same exact head).

## 7. 追加交握｜PT-R03｜治理合併及 main 回讀

原始紀錄：[PR #742 Comment 7398434958](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742#issuecomment-7398434958)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R03｜PR742 governance adoption / exact-head CI readback
> Operator: 「下一輪」, continuing authorized PR742_CIReadback_And_GovernanceMerge. Scope: CI readback and merge only, no new design/content changes.
> Exact head 1fad98a861cae775f938bc0e5bffa7198c584ae5. Both required PR workflows completed success: English DB CI 47244810242/job144745239480, FULL route, 1380 passed in 1158.00s, JSON626/626, governance/UTF8/pytest/validator/builder PASS, exit0; canonical governance 47244810263/job144745239099 success. Three changed Markdown files only. Prior PT-R02 comment 7398375969 independently retrieved. Marked ready, squash merged PR742 -> 58a4ca5164bca54ec7aba46b10c159c53e57b77b. main ref exact; all three main file blobs match tested head (43726547da6a6939ec1c367560bc0fa8fd56d9ba, c869ae4eb2fabd136252047cf3e16b33a91f540b, 3d525e08e09cc94b255e344d3a88d0174ab2f89c). Postmerge workflow query returned no run yet; no postmerge CI PASS claimed.
> GPT-6.2 scoped active audit: AUD01/02/03/06/07/08 PASS (authorized docs only, original teaching authority unchanged); AUD04/05 N/A (no teaching work); AUD09 PASS for exact-head CI and main content identity, postmerge CI NOT_VERIFIED; AUD10 historical record intact, PR comment persistence provisional, Markdown append pending. No new correction or scope expansion identified. Same-model review, not independent assurance. Preserve PT-R02 and PT-R03 in next authorized meeting-file update; do not trigger a new full CI solely to log CI completion. This temporary comment workaround remains a deviation from literal section10 Markdown persistence, not a formal policy change.
> PR741 remains OPEN DRAFT, unmerged, head9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4; mergeable=false readback immediately after main change (cause not isolated). Recheck base/head compatibility before any merge; no PR741 changes made. Actual R2R1 Windows result still required; no fresh selector/human acceptance claimed. Next: return to U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge, subject to postmerge CI readback and main compatibility preflight.

## 8. 追加交握｜PT-R04｜Unit01 R2R1 前置驗收

原始紀錄：[PR #741 Comment 7399086228](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7399086228)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R04｜2026-12-04｜Unit01 R2R1 exact-head acceptance preflight
> Operator: 「下一輪」, returning to the approved Unit01 Canonical23 closeout. Read-only preflight; no code, authority, DB or new task expansion.
> Governance PR742 postmerge main 58a4ca5164bca54ec7aba46b10c159c53e57b77b: push CI 47247838746/job144755561901 FULL 1380 passed in 1140.27s, JSON626/626, exit0; canonical governance 47247838689/job144755561077 success. Main ref verified. Comparison d80a68d8dc3155acab96e8f6ec5cb02e815b8f03...58a4ca5164bca54ec7aba46b10c159c53e57b77b shows exactly 3 governance Markdown paths; PR741 exactly 3 renderer/test paths, overlap=0. PR741 mergeable=true now, OPEN DRAFT, unmerged; head unchanged 9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4; historical CI46846229598 success (403 tests). No actual conflict inferred from previous transient false. No branch update required for executing existing exact-head package.
> Inspected available ZIP inventory and result.json. The only ExactHead Result archive is historical U01_Canonical23_ExactHead_Result_20261202_162351_343093.zip, SHA256 546f5a23b206ce00480a6bc4e924820f4072321225e312c9b85e6b178b315503, actual_head c7c1fd006bac47233a9d6209438ca57c12391d99, FAIL_OR_BLOCKED. Both R2R1 runner copies byte-identical SHA256 0fd42fb31d4b65e25304f2973f1f88b4b2991e065c831450161b419068c0f1d9, 19 entries, CRC clean; run_reacceptance.py pins current head 9c5e90dc... and calls R2R1 --canonical23-accepted-replay. These are INPUT packages, not output evidence. New result ZIP not available in current mounted inputs. No new Windows execution, fresh selector, human acceptance or merge claimed. Required operator action: run existing R2R1 RUN_WINDOWS.bat, return newly generated ExactHead_Result ZIP.
> Scoped GPT-6.2 active audit under governance §10; historical PT01-03/04/05, PT02-03/05/07/08/09, PT-G02–07, PT-R02/03 relevant. AUD01/02/03/06/07/08 PASS scoped preflight (approved unchanged task, version and source checks, no new design). AUD04/05 N/A to read-only preflight; no new teaching evidence. AUD09 BLOCKED for new actual output; historical CI and postmerge governance CI distinguished. AUD10 provisional comment, Markdown append pending; preserve PT-R02/03/04 at next authorized file update without perturbing exact-head harness or repeatedly triggering CI. No claim of independent audit. No approval conflict observed, no new duplicated development or scope expansion, no new correction to course. Audit status BLOCKED_MISSING_NEW_RESULT; MEETING_RECORD provisional PR comment (record write/readback separate from Markdown persistence). Mainline remaining gates: new R2R1 actual output acceptance, final operator acceptance/PR741 merge and main readback. NEXT_SHORT_STEP=U01_Canonical23_R2R1_ExactHeadResultReadback_Then_FinalAcceptanceAndMerge.

## 9. 追加交握｜PT-R05｜R2R1 實際輸出與 Form03 分頁差異

原始紀錄：[PR #741 Comment 7399555255](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7399555255)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R05｜2026-12-04｜R2R1 actual Windows result readback and scoped active audit
> Operator uploaded U01_Canonical23_ExactHead_Result_20261204_103952_911123.zip and requested inspection. Scope: actual-output QA only; no production code, QuestionBank, selector, scoring, authority or CI changes.
> Archive SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1, 27 entries, CRC clean. result.json reports actual/expected head 9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4, input PASS, canonical renderer exit 0; execution log confirms R2R1 --canonical23-accepted-replay and STATUS=PASS_CANONICAL23_ACCEPTED_R4_PRESENTATION, 12/12 machine preflight. Original accepted R4 SHA bbef3d8aa0960f9c6db370e2f1733377cc04be988bb1977fa6504c8b2fb52db7; Review ZIP SHA 7faf321af0cea0cec91dd257fc0c989910c4a3b454be4cdf750841878bdbc03a. Independently checked actual artifacts vs manifest: 12 PDF hashes + 12 normalized LF HTML hashes match, exact normalized HTML vs Review 12/12, 23 target card changes and 217 other cards unchanged vs original baseline HTML, 240/240 normalized PDF card texts and all ordered Q01–20 IDs, 39 total pages. Form01 Q05/Q10/Q15 Example absent, legitimate Q20 Example retained. Last scene F01–03 page4 Q16–20 preserved. No extracted text bounding boxes outside page; rendered overview all 39 pages inspected and F03 pages 2/3 at larger size, review F03 page2 inspected. This is machine/AI review, not independent human acceptance.
> Strict comparison gate remains FAIL with exactly one PAGE_QUESTION_ASSIGNMENT_MISMATCH: F03 Review page2 Q07–13, page3 Q14–15; new page2 Q07–12, page3 Q13–15. Page1 Q01–06 and page4 Q16–20 same. All other 11 forms page assignments match. Q11 dialogue wraps onto an extra line in Windows output vs reference single line, sufficient observed layout difference for Q13 moving as a complete card; precise font/browser cause not isolated. Q13 prompt, tokens and answer lines intact on page3; no missing question, split card at that boundary, or old lone-Q20 last-page defect. Recommend narrowly accepting this one evidenced layout variance (not a general gate relaxation), subject to explicit operator approval and final visual/pedagogical acceptance; do not change renderer or reprint 12 forms solely to force exact page number unless operator requires it. Original result FAIL retained, no retroactive PASS or fresh selector proof. Manifest human visual/pedagogical pending 12 each. Source mutation post-run harness check was not reached because comparator exited 1; manifest declares unchanged, not independent runtime mutation proof.
> Audit GPT-6.2, scoped: AUD01/02/03/06/07/08 PASS against relevant PT01-03/05, PT02-05/07/08/09, PT-G02–06 and PT-R04. AUD04 PASS for targeted content parity only; broader semantic review not repeated. AUD05 N/A learner effectiveness not tested. AUD09 BLOCKED strict pagination + human gate; AUD10 provisional PR comment persisted, Markdown consolidation pending (PT-R02–05). No new design, no approval conflict observed, no code changes, no new CI. Preserve original failure. NEXT_SHORT_STEP=U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge; PR741 remains draft until gates resolved.

## 10. 追加交握｜PT-R06｜國際學校 ESL/EAL 稽核研究提案

原始紀錄：[PR #742 Comment 7399666200](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742#issuecomment-7399666200)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R06｜2026-12-04｜International-school ESL/EAL standards for active audit — research proposal
> Operator asked whether the auditor could use second-language standards tables used in international schools. Read-only official-source investigation, not approval to alter curriculum, admission or existing PR741 gates.
> Sources (official web pages checked this round):
> - Cambridge Primary English as a Second Language (0057): https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-primary/curriculum/english-as-a-second-language/ ; CEFR-based integrated curriculum for learners using another language at home; Reading, Writing, Use of English, Listening, Speaking.
> - Bell Foundation international-school EAL assessment: https://www.bell-foundation.org.uk/our-work/with-international-schools/eal-assessment-framework-for-international-schools/ ; formative assessment, targets and support, international version available with free registration. Public level descriptions https://www.bell-foundation.org.uk/resources/eal-assessment-framework/levels-of-proficiency-in-english/ ; bands A–E, not CEFR equivalences. Full primary international descriptors not yet obtained or mapped.
> - WIDA ELD 2020: https://wida.wisc.edu/teach/standards/eld ; grade-level language expectations, six proficiency levels, social/instructional and curricular language. Use as supplementary age/grade-aware reference, not impose grade-level academic content as A1 grammar release requirement.
> Proposal: retain CEFR/EGP/EVP/Cambridge and existing AUD01–10 as authority. Add a lightweight standards-reference lens inside AUD03–06, not a new platform: intended language function; input comprehension; grammatical accuracy; productive independence; interaction and scaffolding; transfer/retention evidence. Record source/version/exact descriptor once available, applicable Unit/KP/task family, available artifact/evidence, COVERED/PARTIAL/NOT_COVERED/NOT_TESTED/N/A, specific gap, and bounded corrective candidate. Distinguish material opportunity from measured student ability, controlled vs independent production, and missing modality vs out-of-scope. Never infer Bell/WIDA levels or CEFR achievement from 240 printed cards or CI. Pilot Unit01 review-only after operator approval, prioritize demonstrated gaps, no new mandatory release gate or parallel curriculum. Keep actual Form03 page variance decision and final operator acceptance pending; do not reopen Canonical23 or other units on the basis of this research proposal.
> Scoped same-model GPT-6.2 audit: AUD01/02/03/06/07/08 PASS for consistency of proposal with existing objective and official overview sources, no new scope implementation; AUD04/05 NOT_TESTED (no actual materials or learner assessment conducted in this round); AUD09 PASS for honest evidence boundaries; AUD10 provisional PR comment, Markdown consolidation pending PT-R02–06. No code change, no new CI, no new canonical authority. Proposal not an approved contract. Keep current mainline NEXT_SHORT_STEP=U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge.

## 11. 追加交握｜PT-R07｜國際標準原始文件恢復

原始紀錄：[PR #742 Comment 7399742500](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/742#issuecomment-7399742500)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R07｜2026-12-04｜ESL/EAL original standards source recovery
> Operator explicitly requested GPT-6.2 web research, not user-supplied files. Read-only source acquisition and bounded preliminary mapping; no Unit01 release gate change, no new curriculum/system.
> S-EAL01 Cambridge Primary ESL 0057: official overview https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-primary/curriculum/english-as-a-second-language/ ; Cambridge-authored 2020 curriculum framework publicly hosted by school https://www.pea.ae/linkfiles/English-as-a-Second-Language-Curriculum-Framework-0057_tcm142-592536.pdf ; official teacher support https://primary.cambridgeinternational.org (login may be required). Actual PDF text opened, screenshots inspected pp5,15,16,18,19. Stage1–2 priority A1 (progression diagram overlaps levels, no exact equivalence). Preliminary partial mapping: U01 1Us.01 (a/the reference to familiar objects; an not separately named), U02 1Uv.07 (singular/plural -s/proper nouns), U03 1Us.03 (subject AND object pronouns; only subject part in current unit), U04 1Uv.04 and subset 2Uv.04, U05 subset 1Ug.02 and 1Ug.05; cross-unit 1Sc.02/03, 1Ld.02, 1Wc.01. Not entire descriptor coverage. No later-unit grammar unlocked.
> S-EAL02 Bell international primary resource hub https://www.bell-foundation.org.uk/resources/detail/assessment-framework-primary-2/ lists Primary Descriptors, support strategies, tracker and international guide. Direct download endpoints /download/7634/ and /download/10019/ not accessible to web retrieval. Publisher-authored Primary descriptors Version 2 September 2019 text available at Wigan council https://www.wigan.gov.uk/Docs/PDF/Business/Professionals/Educational-support/Bell-Primary-Foundation-EAL-Assessment-Framework.pdf ; older publisher-hosted v1.1 https://www.bell-foundation.org.uk/app/uploads/2018/07/EAL-Assessment-Framework-for-Schools-Primary.pdf screenshot p6 verified (historical only). International guide copy https://padlet-uploads.storage.googleapis.com/1793575819/893134f873a036a5030648ca0ae4d970/EAL_Assessment_Framework___A_Guide_for_International_Users.pdf text p6 confirms four domains, five bands, ten descriptors each = 200 primary descriptor positions (not 200 mastery claims). V2 and guide screenshot attempts failed; text readable. Verify current official download version before freezing; use v2 provisional reference, not v1.1 as current. 
> S-EAL03 WIDA official grades 2–3 materials 2020 ed / 2021 booklet v1.0, 50 pages https://wida.wisc.edu/sites/default/files/resource/WIDA-ELD-Standards-Framework-2020-Edition-Grades-2-3.pdf ; text read, screenshots failed both official and Utah education mirror. pp19–21 three language dimensions and five criteria; pp30–31 ELD-SI.K-3.Narrate/Inform/Explain/Argue; pp44–45 receptive/expressive PLDs. Select Inform as candidate for familiar-object description, not import academic grade-level demands wholesale. 
> Scoped audit AUD01/02/03/06/07/08 PASS for research source recovery and bounded proposal; AUD03 current Bell download identity and Cambridge latest authenticated version NOT_VERIFIED. AUD04/05 NOT_TESTED (no new material or learner test); AUD09 source limits explicit; AUD10 provisional PR comment, consolidated Markdown pending PT-R02–07. No code/authority/CI changes. No actual full descriptor extraction or mapping claimed. Use original source links and concise Chinese paraphrases; no bulk copyrighted content republication. Mainline unchanged: Form03 variance disposition and final operator acceptance before PR741 merge. Proposed next research action only if approved: focused Unit01 standards-to-existing-task crosswalk, coverage/partial/not tested/later unit, using approved content and avoiding blanket release gate.

## 12. 追加交握｜PT-R08｜Unit01 國際標準對標試行

原始紀錄：[PR #741 Comment 7400226736](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/741#issuecomment-7400226736)。以下為原始紀錄正文完整保存，內文狀態屬該輪當時的證據，不改寫為目前狀態。

> ## PT-R08｜ESL-EAL-01｜Unit01 external standards crosswalk pilot
> Operator continued approved source-recovery research. Scope: read-only mapping of the actual 12 Windows learner Forms (not all U01 teaching assets, not new mandatory release gate). GPT-6.2 sequential reviewer/auditor; no independent review or learner results. Source archive U01_Canonical23_ExactHead_Result_20261204_103952_911123.zip, SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1, CRC clean, result head 9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4. Strict Form03 pagination remains FAIL pending operator disposition; no merge claimed.
> Actual HTML activity classification (12x20=240, all 240 classified by displayed prompt): R96 = first-mention choice54, NP choice18, second-mention choice11, same-reference phrase identification13. W96 = NP cues14, order25, second mention15, error correction10, one sentence21, two connected sentences11. S48 = sentence frame8, short sentence16, complete sentence12, connected two sentences12; practice only. Five written Guide dialogues; not actual listening or turn-taking. No img elements in 12 HTML; zero listening-labeled activities. These are printed Forms only; separate teaching resources and live tutor interaction not audited. W32 complete-sentence tasks, S40 without full sentence frame, still topic/word or task prompts. S12 connected-sentence prompts do not explicitly require first/second reference; W11 explicitly do. Cannot equate prompt autonomy with performance. Counts overlap if crosswalk dimensions reuse tasks.
> Sources reopened: Cambridge Primary ESL 0057 September 2020 v1, school-hosted PDF https://www.pea.ae/linkfiles/English-as-a-Second-Language-Curriculum-Framework-0057_tcm142-592536.pdf screenshots pp15–19 inspected (Stage1/2). Bell Primary Sep2019 v2 official resource https://www.bell-foundation.org.uk/resources/detail/assessment-framework-primary-2/ and publisher-authored school copy https://www.oldfieldprimary.com/attachments/download.asp?file=3746&type=pdf (8pp text); Oxfordshire mirror https://schools.oxfordshire.gov.uk/sites/default/files/2025-02/EAL-Assessment-Framework-Primary-Descriptors.pdf#page=1 text table. Bell screenshots pp4–7 failed; no latest international download identity verified. Terms on p2 restrict modification/translation/sharing; reference identifiers/locations and project-specific findings only, no full copied/translated table. WIDA 2020 Grades2–3 https://wida.wisc.edu/sites/default/files/resource/WIDA-ELD-Standards-Framework-2020-Edition-Grades-2-3.pdf p44 interpretive screenshot succeeded; p45 expressive screenshot failed. No full framework extraction or CEFR level conversion.
> Selected crosswalk (COVERED refers to opportunity for narrow scoped skill, not full descriptor or mastery):
> C01 1Us.01 p16, COVERED narrow article-reference target; R54+18+11+13 and W11 explicit connected-reference task F08Q14 etc. Official descriptor explicitly names a/the; project an remains authorized. C02 1Sc.02 p15, PARTIAL familiar-object subset; S F03–06 and F07–09, no all people/actions coverage. C03 1Sc.05 p15, PARTIAL rehearsal opportunity S8 F01–02; actual pronunciation/rehearsal not observed. C04 1Sc.06 p15, PARTIAL grammar production in S48, actual accuracy untested. C05 1Wc.01 p15, PARTIAL supported factual writing W32 full sentences; personal information not required. C06 2Wca.04 p17, PARTIAL W32 production, no explicit planning proof. C07 2Rd.02 p18, PARTIAL reference comprehension R24, illustrated text not evidenced. C08 1Ld.02/03 p15, NOT_COVERED_IN_FORMS listening instructions/questions; oral evidence not tested. C09 1Sc.03/1Sor.02 p15, NOT_COVERED_IN_FORMS reciprocal questions/turn-taking; five printed dialogues assess articles only. C10 1Rd.03/04 p16, NOT_COVERED_IN_FORMS picture-supported reading; separate resources not audited. C11 2Uv.10 p19, PARTIAL carrier exposure; there-is/are full target not assumed or unlocked. 
> Bell location references: p5 Speaking A rows4/5/9 and B row2 -> naming, guided expression and connected speech opportunities (partial S48 progression); p5 B1/B3 -> responding to others, no live interaction evidence; p7 Writing C row2 and B9 -> W32 and article cues, partial; p4 Listening A2 -> not measured in Forms; p6 Reading & Viewing A6/B9 -> no illustrated text in Forms. No Bell band awarded. WIDA p44 organization/cohesion/density/grammar/precision: explicit W11 reference and R24 reference tasks offer limited cohesion practice, S12 connected speech prompts lack explicit same-referent requirement. No WIDA level awarded.
> Findings: F1 retain scaffolding progression and content, no wholesale rewrite; F2 verify existing live tutor/speaking activity authority for true interactive first/known reference; F3 verify separate listening/visual assets before asserting unit-wide gap; F4 investigate S12 criterion alignment to W11 same-reference intent, as a later bounded teaching candidate, not current Canonical23 defect; F5 actual learner retention/transfer remain NOT_TESTED. No new task family, content, model pin, media or grading standard. No CI trigger. 
> AUD01/02/03/06/07/08 PASS scoped (official source selection, existing approved boundaries, no parallel system); AUD03 limitations above; AUD04 PARTIAL targeted activity-function review, not full linguistic validation; AUD05 NOT_TESTED actual learner outcomes; AUD09 PASS evidence distinctions, original strict FAIL preserved; AUD10 provisional PR comment, Markdown consolidation pending PT-R02–08. Research complete for selected Unit01 pilot, full external descriptor extraction intentionally deferred. Mainline next = U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge; do not block with supplementary standard review.

## 13. 追加交握｜PT-R09｜2026-12-04｜會議紀錄主檔持久化 FullFix

- 使用者指出會議紀錄未落實。本輪回讀 main 58a4ca5164bca54ec7aba46b10c159c53e57b77b、治理第10節及 PR741/742 原始 comments，確認主檔只有 PT-R01，PT-R02–08 七輪全部暫存在 PR comments。七筆來源皆存在，不等於已完成主檔寫入。
- 缺陷 MR-01：AUD10 未充分履行紀錄持久化稽核；暫存方式由 AI 自行採用以避免 CI head 漂移，未按既有治理完成後續整合。舊輪的 scoped audit 與 CI 結果保留；其 Markdown persistence 不應視為 PASS。不得以此聲稱舊輪已實際重讀所有相關歷史；當時可驗證程度依各輪原證據。
- FullFix：沿用原主檔，將 PT-R02–08 七份原始 PR Comment 正文逐字轉為 Markdown 引用並按 ID 順序追加，附原始連結；保留 PT-R01、57筆歷史決策與16項跨單元改善（含於57筆）、13項研究來源。新增 PT-R09，無改寫過去批准、失敗、研究限制、教材結果。歷史日期與最新狀態分離。
- 範圍：僅本 Markdown 的一個文件修復 PR，依 §10.3 自動修正可證明的紀錄缺陷權限。不得變更 AGENTS、治理政策、教材、renderer、題庫、PR741 head 或 CI workflow。不建立新平台，不修改 CI 觸發規則。主檔合併前狀態 COMMITTED_PENDING_ADOPTION；實際寫入、精確回讀、CI 與合併狀態以 PR 證據為準。
- 後續執行既有 §10：每輪開始讀取相關歷史與未結案事項；交握前必須驗證本輪記錄已寫入 docs/meetings 的授權分支或 PR 並回讀。PR comment 只可暫存正在進行的固定-head CI 證據，不能取代主檔或無限延期；若仍未寫入，AUD10 必須標明 BLOCKED，不可用「已更新」掩蓋缺口。CI 回讀證據可在固定 commit 的 PR 上引用，不因報告同一 commit 的結果反覆改動已驗收 head。此為落實既有要求的作業處置，非另立或放寬正式治理。
- 本輪 GPT-6.2 稽核：AUD01/02/03/06/07/08 PASS scoped（既有核准、原始紀錄、單檔範圍）；AUD04/05 N/A；AUD09 PASS scoped（保留原 FAIL 與尚未核准的 Form03 例外，學生效果未測）；AUD10 歷史 FAIL（7輪缺主檔）→修復候選追加完成，正式持久化待 GitHub 回讀及合併。不是獨立第三方稽核。
- 主線不變：Unit01 R2R1 240/240內容與12/12 HTML parity；Form03 Q13 page variance 尚待使用者核准及最終人工驗收，PR741仍未合併。ESL/EAL 對標屬研究參考，不追加發布條件。NEXT_SHORT_STEP = U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge（文件修復 PR 另循既有 CI gate，不擴張教材任務）。

## 14. 追加交握｜PT-R10｜2026-12-04｜會議紀錄 FullFix CI 回讀與合併

- 使用者「下一輪」，承接已核准的 PR743 文件修復合併。回讀治理 §10、PR743 exact head `62f657d4f82590963a7ed88a15bcc6978d1e615c`、九輪紀錄及原始缺陷 MR-01；未開始新教材任務。
- 已驗證 PR743 原始 CI [47260857185](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/47260857185)，job 144799659967 completed/success；CI_ROUTE=DOCS_ONLY、CI_IMPACT_REASON=ordinary_docs_only、CI_PYTEST_STATUS=SKIPPED_DOCS_ONLY、治理文件6項檢查 PASS、validator/builder discovery PASS、CI_EXIT_CODE=0。原始 PR 僅本 Markdown，PT-R01–09 全部存在且唯一。文件專用 CI 不代表新程式測試或教學效果驗收。
- 新發現：現有 CI 已有 ordinary docs-only 路徑，不應為避免大型回歸而將會議紀錄長期留於 PR Comment。直接重用既有路徑，無需修改 CI trigger、治理政策或建立新系統。原歷史暫存失敗保留。
- 本輪交握先追加到原 Markdown（同一 PR743），保留舊全文，不另開 PR。新增紀錄後必須驗收新 head，才可合併；後續該固定 head 的 CI/merge/main 回讀是本輪同一工作之驗收證據，由 PR 狀態及連結證明，不因回報每項驗收結果再產生新 commit。若 CI 未完成，明確標記 PENDING；不把舊 head PASS 沿用至新 head。以 [PR743](https://github.com/cobelinfuture-Kobel/English_Learning_DB/pull/743) 的實際最新 head/merge commit/CI 作為本段執行證據，不預先宣告合併成功。
- GPT-6.2 主動稽核：AUD01/02/03/06/07/08 PASS（範圍僅已核准文件修復；依據原治理及實際 CI）；AUD04/05 N/A（無教材或學習測驗）；AUD09 PASS（舊 head DOCS_ONLY 結果如實記錄，新 head CI 未驗）；AUD10 原九輪完整、此次 PT-R10 寫入及精確回讀後才可 PASS，main 採納以實際 merge 為準。無新增核准衝突、重複系統或擴張任務；同模型非獨立稽核。
- 教材主線不變：PR741 Form03 Q13 分頁差異需使用者例外核准及最終人工驗收；不得將「下一輪」解讀為該例外核准。NEXT_SHORT_STEP：完成本 PR 最新文件 head 的 CI 與 main 回讀後，回到 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。

## 15. 追加交握｜PT-R11｜2026-12-04｜Unit01 上手性稽核與入門導學試行設計

- 使用者需求：「下一輪, unit01教材是否改善, 如何上手更加容易」。Scope：既有 Unit01 教材上手性唯讀稽核及可執行試教提案；不直接更改240題、QuestionBank、renderer、正式課綱、既有精熟門檻或 PR741。回讀 PT01-01/03/07–12、PT-G01/09/10/11/13/16、PT-R08–10；既有固定10課方案已撤回，不重新建立固定課數。
- 來源及實際核對：本輪開啟 R2R1 原 ZIP U01_Canonical23_ExactHead_Result_20261204_103952_911123.zip 內 Form01/02/03/07/08/10/12 HTML 正文；PT-R08 有前輪240題統計，本輪未重算全部240題。GitHub main `fe595f7254f30c9ad4dcf5ec085f80bc6b308690` 中 [Pre-Learning V2 builder](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/fe595f7254f30c9ad4dcf5ec085f80bc6b308690/ulga/builders/build_a1fs_ops_v1_unit01_prelearning_v2_fullfix.py) blob fc360246705fbf852678b930aa62ebfb55ae17f6，讀取 payload 及七頁模板：8核心片語、16名詞、6形容詞與very、三組first/repeat context、四個learner frames、6 guided checks、worked example與2 guided production、獨立片語→句子、22詞reference。讀取 exact7 print 與 visual acceptance test 定義，未執行測試；R2R1 ZIP 無Pre-Learning PDF，不能稱本輪已完成實際七頁成品驗收。原 D0 ZIP inventory亦有12 Forms，無Pre-Learning成品。PR743 postmerge CI47261572684 success（workflow metadata）；PR741 head9c5e90dc… mergeable=true, not merged；Form03 差異及最終人工驗收未核准。
- 具體障礙：F01Q01同時需要apple、I can see、英文指令、first mention概念；不是純冠詞診斷。F01Q03/04有提示片語及重組，F01Q05有句型骨架；F01Q19才直接填第二次指涉。F02Q11 old book、Q01 very big box 增加聲音規則及片語負荷。F03Q05起逐步撤句型骨架；F07Q04/05單句，F08Q14明確同物再指涉雙句，F10Q05只要求雙句與bed，未明示同一物件；保留 PT-R08 的 RECHECK，不判為已證實缺陷。已有 Pre-Learning 內容與鷹架，不應另建一套教材；目前改進點為家長/導師如何安排其使用順序及診斷先備負荷，非刪除既有題目。
- 研究依據（本輪查官方公開網頁）：Cambridge Primary ESL 0057 https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-primary/curriculum/english-as-a-second-language/ （PT-R07/08 已映射 1Us.01）；Bell modelling https://www.bell-foundation.org.uk/resources/great-ideas/modelling/ 、scaffolding https://www.bell-foundation.org.uk/resources/great-ideas/scaffolding/ 、from talk to writing https://www.bell-foundation.org.uk/resources/great-ideas/from-talk-to-writing/ 、comprehensible English https://www.bell-foundation.org.uk/resources/great-ideas/comprehensible-english/ ；IES WWC practice guide https://ies.ed.gov/ncee/wwc/PracticeGuide/1 （worked examples與獨立練習交替、主動提取）。屬支持教學方法的依據，未證明本提案已有效。
- 導學試行（PROPOSED，僅重用現有權威例句和資產；不設固定課數或正式分數）：① 先備：拿書、袋、蘋果等實物，辨認名詞與 I can see / This is 指令；不會就先示範。② 片語：從 a book / an apple 等熟悉搭配朗讀→遮住英文→換已學物品；以冠詞後第一個聲音，而非字母或名詞本身選 a/an，稍後才做 old book / very old book 對照。③ 句子：現有 Page6 worked example old + book → an old book → This is an old book；換 red + book / blue + bag，自主完成後才撤提示。④ 語境：使用現有 Page4 I can see a cat. The cat is near the door. 或 There is an apple in the box. The apple is red. 實物/動作說明首次介紹及雙方已知指涉；the 並非只能第二次出現。⑤ 先口說後寫作：導師先示範一次，再換物品讓孩子說片語、完整句，再進入 Form01 Q01/03/04/05；示範不使用下一道評量的完整答案。⑥ 依原Form01–12進度循序使用，不必一次做完整卷；四場景每場5題可作小段；其後無提示完成現有W/S task，若口說同物指涉是明確教學練習目標，導師可在非正式試教另加口頭指令，不改題幹或評分。⑦ 下一次學習先用不同已學物品無提示重測，記錄實際間隔，之後才回饋。不把試教示例當新canonical sentence。
- 可驗收試行（候選而非正式 gate）：記錄名詞/指令理解、a/an聲音選擇、NP、完整單句、同物指涉、實際提示層級(獨立/詞提示/句首/完整示範)、錯因與更換情境表現；先做少量未練過的等級相符題，再比對導學後及下次課的同技能不同題，報原始正確數/總數、提示次數、是否自主及時間，避免同題背誦；家長/導師只需根據錯因回讀相應頁。不以一次小樣本或主觀易懂宣稱學習效果、CEFR/Bell/WIDA band 或正式精熟。若效果不佳才提出具證據的 Pre-Learning 小幅修改。
- 主動稽核 GPT-6.2：AUD01/02/03/06/07/08 PASS scoped（回讀相關決策、原始正文及研究、重用原系統）；AUD04 PASS scoped 對上述既有例句/導學範圍，非全240題語意重審；AUD05 NOT_TESTED（待實際試教）；AUD09 PASS scoped（區分設計、成品與學習效果，保留原Form03 FAIL）；AUD10 本輪先寫入正式docs/meetings授權PR，回讀後才PASS，CI/merge以實際PR證據為準。未發現需修正教材的確定缺陷；一項試教提案待驗，不新增平行教材。無程式、資料庫、評分、教材檔變更。
- NEXT_SHORT_STEP：教材主線仍為 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge；本輪提出的 Unit01 入門導學小規模試教可在既有教材上進行，不成為新增正式發布 gate。先用現有 Pre-Learning 七頁與Form01首場景，不重建題庫。

## 16. 追加交握｜PT-R12｜2026-12-04｜GPT-6.2 教材體驗者 Form01 逐題評分試行

- 使用者詢問：「GPT6-2的模型當作體驗者, 從教材測試逐一打分數 ?」。本輪採用同模型的獨立工作視角（非獨立模型或真人實驗）：先以初學者視角閱讀題面及模擬答案，再依五項固定指標評分，稽核員檢查與既有目標相容。試行僅 Form01 20題，非全240題；不修改教材、分數門檻或 Canonical23 發布 gate。
- 回讀 PT-R11、PT-R08、PT-G01/09/10/11/13/16、PT-R09/10。PR744原 head 06aa7bae4928c90f8873621cc569d1fab7200aa7 的 CI47262567630 completed/success（workflow metadata）；本輪追加 PT-R12 至同一正式文件修訂分支，不另建系統或開新PR；新 head 需重新驗收。
- 實際來源：重新開啟上傳 ZIP U01_Canonical23_ExactHead_Result_20261204_103952_911123.zip，SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1，CRC clean；renderer_output/html/Form01.html 全文20題。未打開答案卷或用官方答案鍵核對；模擬作答按實際題面及指定首次/再次指涉語境，非學生作答資料。未實測聲音、PDF版面、兒童作答時間或實際提示需求；Pre-Learning PDF仍未取得。
- 試行 rubric：C指令清楚度、P先備負荷、N自然度/語境、S適階鷹架、T與當題預定教學功能一致性，各0明顯障礙/1有改善空間/2適切，等權合計10分；P0指題面非目標解碼負荷顯著，不代表超級別或孩子必然失敗。T依當題功能，詞序題不因未測自主冠詞選擇而扣分。假設學生已接觸Pre-Learning、尚未熟練；模型無法真正消除既有英文知識。此為GPT-6.2主觀、有理由的教材上手性 rubric 試行，非Cambridge/Bell/WIDA官方量表或已驗證難度尺度。8–10保留為主、6–7優先檢視/導學、0–5優先確認實質障礙，僅試行排序，不作准入門檻。

| Q | 模擬答案 | C/P/N/S/T | 總分 | 體驗理由 |
| --- | --- | --- | ---: | --- |
| Q01 | an | 1/1/2/2/2 | 8 | first mention術語及I can see需先懂 |
| Q02 | a | 1/0/2/1/2 | 6 | 四輪Guide/You文字與長指令增加非目標理解負荷；後文bag提供指涉非直接冠詞答案 |
| Q03 | a blue bag | 1/1/2/2/2 | 8 | describing word與complete noun phrase術語需示範 |
| Q04 | an apple | 2/2/2/2/2 | 10 | 範例與兩詞重組清楚；只測詞序，不測自主選冠詞 |
| Q05 | This is a bag. | 2/2/2/2/2 | 10 | 句架及Word提示適合早期口說 |
| Q06 | a | 1/1/1/2/2 | 7 | There is a room at home文法可接受但資訊過於空泛；first mention術語 |
| Q07 | a | 1/1/2/2/2 | 8 | There is及first mention需先懂 |
| Q08 | a bed | 1/2/2/2/2 | 9 | noun phrase術語；簡短片語練習適切 |
| Q09 | a bed | 2/2/2/2/2 | 10 | 詞序重組清楚，非獨立選冠詞 |
| Q10 | This is a box. | 2/2/2/2/2 | 10 | 句架清楚 |
| Q11 | a | 1/1/2/2/2 | 8 | near the tree與first mention增加先備負擔 |
| Q12 | a | 1/1/2/2/2 | 8 | first mention及句型理解 |
| Q13 | a cat | 1/2/2/2/2 | 9 | noun phrase術語 |
| Q14 | a cat | 2/2/2/2/2 | 10 | 詞序重組，非獨立冠詞選擇 |
| Q15 | This is a tree. | 2/2/2/2/2 | 10 | 句架清楚 |
| Q16 | a | 1/1/2/2/2 | 8 | There is / in the park及first mention |
| Q17 | a | 1/1/2/2/2 | 8 | 同上，近似練習可比較聲音選擇但不代表遷移 |
| Q18 | a park | 2/2/2/2/2 | 10 | 詞序重組清楚 |
| Q19 | the party | 1/1/2/2/2 | 8 | 唯一直接要求second mention的題；較晚出現，先導學Page4 |
| Q20 | This is a park. | 2/2/1/2/2 | 9 | 合法Example保留；若無實物/圖示指向，This is語境較抽象 |

- 結果：174/200（8.7/10）；分項 C/P/N/S/T = 28/29/38/39/40, 每項分母40；優先檢視 Q02(6)、Q06(7)；其他18題8–10。分數只代表本輪設計判斷，不代表學生正確率或學習效果。Reading 8題、Writing 8題、Speaking 4題；Q19是Form01唯一直接要求再次指涉的題，不據此宣告整Unit缺少the。Q02及Q06均保留原題，先示範不相同的例子與理解指令；Q06若後續修句需另經語意、來源、版本及回歸驗收；Q19之前先用現有Pre-Learning Page4教學，正式評量不可直接洩漏答案。Q04/09/14/18提供冠詞字詞，僅是詞序練習，不能計為自主冠詞選擇能力。優先改善現有導學使用方式而非立即重寫。所有示意答案只供家長/導師稽核，非新增canonical資產或學生正式答案卷。
- GPT-6.2 自我稽核：AUD01/02/03/06/07/08 PASS scoped（依原有教學依據及權威，無重建）；AUD04 PASS scoped（Form01文字答案與題面匹配，未重新核對正式answer key）；AUD05 NOT_TESTED（無真人）；AUD09 PASS scoped（不把模型主觀分數當效果或標準）；AUD10待本輪正式Markdown寫入、精確回讀後PASS；CI/merge依新head。未發現已證實需要改題的 blocker；兩個優先檢視項是候選，不自動入庫。原Form03排版例外核准仍未取得；不得視本輪為核准。
- 下一步：先核對評分方法是否符合使用者需求，再按同一固定rubric繼續 Form02–12；不得直接把試行分數當正式發布門檻，先完成當前文件驗收，教材結案主線仍為 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。

## 17. 追加交握｜PT-R13｜2026-12-04｜GPT-6.2 教材體驗者 Form02–12 完整逐題試行

- 使用者「下一輪」核准延續 PT-R12 的固定rubric，以既有12份Forms完成全240題體驗，不重寫教材或建立正式門檻。先回讀 PR744 既有 PT-R08/11/12、PT-R09/10 紀錄持久化規則；原head 75926454c60a98c48c5badfbe2ca71a947c514bb、CI47263436537 completed/success（metadata）。本輪保留 Form01 的既有20題分數，不事後重評；追加 Form02–12 220題，累積240題。
- 實際來源：重新讀取 U01_Canonical23_ExactHead_Result_20261204_103952_911123.zip，SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1、CRC clean；直接解析 renderer_output/html/Form01–12.html 的 article.activity 題面、選項、題型、場景。逐題由 GPT-6.2 判斷並提出模擬作答，重複題型採相同理由代碼，JS 僅彙整數值而非自動代替語意評分。Form01沿用PT-R12；本輪無 answer key、無實際口語/圖像/真人測試。開放式題目答案是合理示例而非唯一答案或已驗證canonical內容。
- 五項 C/P/N/S/T 各0–2分，同PT-R12。後期無句架屬刻意撤除鷹架，不因難度本身扣分；T按當題明示任務功能評分。相同語句與術語採一致尺度；I類 easy to see 判自然語境有改善空間，不代表句子錯誤。P類雙句口說只按明示雙句功能給T2；是否需要明示同物冠詞指涉仍須核對原Speaking authority，未視為已確認缺陷。評分為同模型定性判斷，非客觀兒童難度或正式等級。8–10保留為主，6–7優先檢視，0–5優先隔離問題。
- 累積結果：2128/2400，平均 8.867/10；分項 C/P/N/S/T=345/376/452/475/480, 各分母480；分數分布 6分=5；7分=25；8分=69；9分=39；10分=102。優先檢視 30/240（不是已證實缺陷數）。

| Form | 總分 | 平均 /10 | 6–7分 |
| --- | ---: | ---: | ---: |
| Form01 | 174/200 | 8.70 | 2 |
| Form02 | 174/200 | 8.70 | 1 |
| Form03 | 176/200 | 8.80 | 1 |
| Form04 | 177/200 | 8.85 | 3 |
| Form05 | 179/200 | 8.95 | 3 |
| Form06 | 179/200 | 8.95 | 2 |
| Form07 | 174/200 | 8.70 | 3 |
| Form08 | 177/200 | 8.85 | 4 |
| Form09 | 176/200 | 8.80 | 4 |
| Form10 | 183/200 | 9.15 | 3 |
| Form11 | 179/200 | 8.95 | 2 |
| Form12 | 180/200 | 9.00 | 2 |

### 評分理由代碼（逐題表引用）

| Code | C/P/N/S/T | 理由 |
| --- | --- | --- |
| A | 1/1/2/2/2 | first mention術語與句型/位置語境需先理解 |
| B | 1/0/2/1/2 | 四輪Guide/You與first reply指令造成額外解碼負荷 |
| C | 1/1/2/2/2 | 描述詞/冠詞組合的多重提示與noun phrase術語 |
| D | 2/2/2/2/2 | 有範例及詞塊，詞序重組清楚；非獨立冠詞選擇 |
| E | 2/2/2/2/2 | 早期句架與單字提示適切 |
| F | 1/2/2/2/2 | noun phrase術語需先示範；單一片語辨識/產出適切 |
| G | 1/1/2/2/2 | second mention需追蹤同一物件及解讀兩段指令 |
| H | 2/2/2/2/2 | 短句開放口說，符合逐步撤除句架；答案僅示例 |
| I | 1/1/1/2/2 | 兩句指涉指令另有閱讀負擔；easy to see資訊弱，非文法錯誤 |
| J | 1/1/1/2/2 | room at home語境空泛，first mention及句型另需理解 |
| K | 2/2/1/2/2 | This is搭配park而無可指向的實物或圖示，語境較抽象 |
| L | 1/2/2/2/2 | error/noun phrase術語需解釋，修正冠詞目標清楚 |
| M | 2/2/2/2/2 | 完整單句與item/scene提示適合此階段；題面不限制唯一答案 |
| N | 2/2/2/2/2 | 完整單句口說、指定詞符合撤除句架；非唯一答案 |
| O | 2/2/2/2/2 | 雙句寫作清楚要求首次介紹及同物再次指涉 |
| P | 2/2/2/2/2 | 雙句口說目標清楚，未明示同物指涉；T按題面雙句功能評估，原冠詞目標待核對 |
| Q | 1/2/2/2/2 | First mention標籤需理解，無額外句型負擔 |
| R | 1/1/2/2/2 | a/an取決於冠詞後首音；old/very增加片語負荷 |

### Form02–12 逐題體驗原始紀錄（220項）

| 位置 | 模擬答案 | C/P/N/S/T | 總分 | 理由代碼 |
| --- | --- | --- | ---: | --- |
| F02Q01 | a | 1/1/2/2/2 | 8 | R |
| F02Q02 | a | 1/1/2/2/2 | 8 | A |
| F02Q03 | a big box | 1/1/2/2/2 | 8 | C |
| F02Q04 | an egg | 2/2/2/2/2 | 10 | D |
| F02Q05 | This is an egg. | 2/2/2/2/2 | 10 | E |
| F02Q06 | a | 1/2/2/2/2 | 9 | Q |
| F02Q07 | a | 1/1/2/2/2 | 8 | A |
| F02Q08 | a bed | 1/2/2/2/2 | 9 | F |
| F02Q09 | a bed | 2/2/2/2/2 | 10 | D |
| F02Q10 | This is a bed. | 2/2/2/2/2 | 10 | E |
| F02Q11 | an | 1/1/2/2/2 | 8 | R |
| F02Q12 | a | 1/1/2/2/2 | 8 | A |
| F02Q13 | a new book | 1/1/2/2/2 | 8 | C |
| F02Q14 | a park | 2/2/2/2/2 | 10 | D |
| F02Q15 | This is a park. | 2/2/1/2/2 | 9 | K |
| F02Q16 | a | 1/1/2/2/2 | 8 | A |
| F02Q17 | a | 1/0/2/1/2 | 6 | B |
| F02Q18 | a blue bag | 1/1/2/2/2 | 8 | C |
| F02Q19 | a blue bag | 2/2/2/2/2 | 10 | D |
| F02Q20 | This is a park. | 2/2/1/2/2 | 9 | K |
| F03Q01 | an | 1/1/2/2/2 | 8 | R |
| F03Q02 | a | 1/1/2/2/2 | 8 | A |
| F03Q03 | a bed | 1/2/2/2/2 | 9 | F |
| F03Q04 | a bed | 2/2/2/2/2 | 10 | D |
| F03Q05 | I have a book. | 2/2/2/2/2 | 10 | H |
| F03Q06 | a | 1/1/2/2/2 | 8 | A |
| F03Q07 | a | 1/1/2/2/2 | 8 | R |
| F03Q08 | a box | 1/2/2/2/2 | 9 | F |
| F03Q09 | a red box | 2/2/2/2/2 | 10 | D |
| F03Q10 | I can see a tree. | 2/2/2/2/2 | 10 | H |
| F03Q11 | a | 1/0/2/1/2 | 6 | B |
| F03Q12 | a | 1/1/2/2/2 | 8 | A |
| F03Q13 | a dog | 2/2/2/2/2 | 10 | D |
| F03Q14 | the dog | 1/1/2/2/2 | 8 | G |
| F03Q15 | I can see a park. | 2/2/2/2/2 | 10 | H |
| F03Q16 | a | 1/1/2/2/2 | 8 | A |
| F03Q17 | a | 1/1/2/2/2 | 8 | A |
| F03Q18 | a very old book | 1/1/2/2/2 | 8 | C |
| F03Q19 | a book | 2/2/2/2/2 | 10 | D |
| F03Q20 | I have a bag. | 2/2/2/2/2 | 10 | H |
| F04Q01 | a new book | 1/2/2/2/2 | 9 | F |
| F04Q02 | the desk | 1/1/1/2/2 | 7 | I |
| F04Q03 | the book | 1/1/2/2/2 | 8 | G |
| F04Q04 | a book | 2/2/2/2/2 | 10 | D |
| F04Q05 | I can see a desk. | 2/2/2/2/2 | 10 | H |
| F04Q06 | the | 1/1/1/2/2 | 7 | I |
| F04Q07 | a window | 1/2/2/2/2 | 9 | F |
| F04Q08 | the shop | 1/1/2/2/2 | 8 | G |
| F04Q09 | a shop | 2/2/2/2/2 | 10 | D |
| F04Q10 | I can see a shop. | 2/2/2/2/2 | 10 | H |
| F04Q11 | an egg | 1/2/2/2/2 | 9 | F |
| F04Q12 | an | 1/1/2/2/2 | 8 | A |
| F04Q13 | the orange | 1/1/2/2/2 | 8 | G |
| F04Q14 | an egg | 2/2/2/2/2 | 10 | D |
| F04Q15 | I have an egg. | 2/2/2/2/2 | 10 | H |
| F04Q16 | the | 1/1/1/2/2 | 7 | I |
| F04Q17 | a big box | 1/2/2/2/2 | 9 | F |
| F04Q18 | the toy | 1/1/2/2/2 | 8 | G |
| F04Q19 | a room | 2/2/2/2/2 | 10 | D |
| F04Q20 | I can see a box. | 2/2/2/2/2 | 10 | H |
| F05Q01 | a new book | 1/2/2/2/2 | 9 | F |
| F05Q02 | the book | 1/1/1/2/2 | 7 | I |
| F05Q03 | the book | 1/1/2/2/2 | 8 | G |
| F05Q04 | a small bag | 2/2/2/2/2 | 10 | D |
| F05Q05 | I have a bag. | 2/2/2/2/2 | 10 | H |
| F05Q06 | a blue bag | 1/2/2/2/2 | 9 | F |
| F05Q07 | the book | 1/1/1/2/2 | 7 | I |
| F05Q08 | a book | 1/2/2/2/2 | 9 | F |
| F05Q09 | a book | 2/2/2/2/2 | 10 | D |
| F05Q10 | I have a blue bag. | 2/2/2/2/2 | 10 | H |
| F05Q11 | an apple | 1/2/2/2/2 | 9 | F |
| F05Q12 | an | 1/1/2/2/2 | 8 | A |
| F05Q13 | an apple | 2/2/2/2/2 | 10 | D |
| F05Q14 | an apple | 1/2/2/2/2 | 9 | L |
| F05Q15 | I have an apple. | 2/2/2/2/2 | 10 | H |
| F05Q16 | the | 1/1/1/2/2 | 7 | I |
| F05Q17 | a small bag | 1/2/2/2/2 | 9 | F |
| F05Q18 | the bag | 1/1/2/2/2 | 8 | G |
| F05Q19 | a blue bag | 2/2/2/2/2 | 10 | D |
| F05Q20 | I can see a bag. | 2/2/2/2/2 | 10 | H |
| F06Q01 | a bag | 1/2/2/2/2 | 9 | F |
| F06Q02 | a | 1/1/2/2/2 | 8 | A |
| F06Q03 | a shop | 2/2/2/2/2 | 10 | D |
| F06Q04 | an apple | 1/2/2/2/2 | 9 | L |
| F06Q05 | I can see a shop. | 2/2/2/2/2 | 10 | H |
| F06Q06 | the | 1/1/1/2/2 | 7 | I |
| F06Q07 | a window | 1/2/2/2/2 | 9 | F |
| F06Q08 | the box | 1/1/2/2/2 | 8 | G |
| F06Q09 | a red box | 2/2/2/2/2 | 10 | D |
| F06Q10 | I can see a room. | 2/2/2/2/2 | 10 | H |
| F06Q11 | the | 1/1/1/2/2 | 7 | I |
| F06Q12 | a dog | 1/2/2/2/2 | 9 | F |
| F06Q13 | the dog | 1/1/2/2/2 | 8 | G |
| F06Q14 | a park | 2/2/2/2/2 | 10 | D |
| F06Q15 | I can see a park. | 2/2/2/2/2 | 10 | H |
| F06Q16 | an apple | 1/2/2/2/2 | 9 | F |
| F06Q17 | an | 1/1/2/2/2 | 8 | A |
| F06Q18 | the apple | 1/1/2/2/2 | 8 | G |
| F06Q19 | a park | 2/2/2/2/2 | 10 | D |
| F06Q20 | There is a tree in the park. | 2/2/2/2/2 | 10 | H |
| F07Q01 | a | 1/1/2/2/2 | 8 | A |
| F07Q02 | a blue bag | 1/2/2/2/2 | 9 | F |
| F07Q03 | a bag | 1/2/2/2/2 | 9 | L |
| F07Q04 | I can see a bag in the park. | 2/2/2/2/2 | 10 | M |
| F07Q05 | I have a blue bag. | 2/2/2/2/2 | 10 | N |
| F07Q06 | a | 1/1/2/2/2 | 8 | A |
| F07Q07 | the | 1/1/1/2/2 | 7 | I |
| F07Q08 | a blue bag | 1/1/2/2/2 | 8 | C |
| F07Q09 | I can see a bag. | 2/2/2/2/2 | 10 | M |
| F07Q10 | I have a bag. | 2/2/2/2/2 | 10 | N |
| F07Q11 | the egg | 1/1/1/2/2 | 7 | I |
| F07Q12 | an | 1/1/2/2/2 | 8 | A |
| F07Q13 | the egg | 1/1/2/2/2 | 8 | G |
| F07Q14 | a very big box | 1/1/2/2/2 | 8 | C |
| F07Q15 | I can see a box. | 2/2/2/2/2 | 10 | N |
| F07Q16 | the bag | 1/1/1/2/2 | 7 | I |
| F07Q17 | an | 1/1/2/2/2 | 8 | A |
| F07Q18 | an apple | 1/2/2/2/2 | 9 | L |
| F07Q19 | I have an apple. | 2/2/2/2/2 | 10 | M |
| F07Q20 | I have a small bag. | 2/2/2/2/2 | 10 | N |
| F08Q01 | a | 1/1/2/2/2 | 8 | A |
| F08Q02 | the | 1/1/1/2/2 | 7 | I |
| F08Q03 | the basket | 1/1/2/2/2 | 8 | G |
| F08Q04 | a tree | 2/2/2/2/2 | 10 | D |
| F08Q05 | I can see a tree. | 2/2/2/2/2 | 10 | N |
| F08Q06 | the book | 1/1/1/2/2 | 7 | I |
| F08Q07 | a | 1/1/2/2/2 | 8 | A |
| F08Q08 | a book | 1/2/2/2/2 | 9 | L |
| F08Q09 | I have a book. | 2/2/2/2/2 | 10 | M |
| F08Q10 | I have a bag. | 2/2/2/2/2 | 10 | N |
| F08Q11 | the | 1/1/1/2/2 | 7 | I |
| F08Q12 | a shop | 1/2/2/2/2 | 9 | F |
| F08Q13 | I can see a robot. | 2/2/2/2/2 | 10 | M |
| F08Q14 | I can see a robot. The robot is blue. | 2/2/2/2/2 | 10 | O |
| F08Q15 | I can see a toy shop. | 2/2/2/2/2 | 10 | N |
| F08Q16 | a | 1/1/2/2/2 | 8 | A |
| F08Q17 | the | 1/1/1/2/2 | 7 | I |
| F08Q18 | a toy | 1/2/2/2/2 | 9 | L |
| F08Q19 | I have a toy. | 2/2/2/2/2 | 10 | M |
| F08Q20 | I can see a bed. | 2/2/2/2/2 | 10 | N |
| F09Q01 | the desk | 1/1/1/2/2 | 7 | I |
| F09Q02 | a | 1/1/2/2/2 | 8 | A |
| F09Q03 | an apple | 1/2/2/2/2 | 9 | L |
| F09Q04 | I have an apple. | 2/2/2/2/2 | 10 | M |
| F09Q05 | There is a desk in the classroom. | 2/2/2/2/2 | 10 | N |
| F09Q06 | the cat | 1/1/1/2/2 | 7 | I |
| F09Q07 | a tree | 1/2/2/2/2 | 9 | F |
| F09Q08 | I can see a cat. | 2/2/2/2/2 | 10 | M |
| F09Q09 | the cat | 1/1/2/2/2 | 8 | G |
| F09Q10 | I can see a tree. | 2/2/2/2/2 | 10 | N |
| F09Q11 | a | 1/1/2/2/2 | 8 | A |
| F09Q12 | the | 1/1/1/2/2 | 7 | I |
| F09Q13 | a birthday party | 1/2/2/2/2 | 9 | L |
| F09Q14 | I can see a dog. | 2/2/2/2/2 | 10 | M |
| F09Q15 | There is a tree in the park. | 2/2/2/2/2 | 10 | N |
| F09Q16 | the box | 1/1/1/2/2 | 7 | I |
| F09Q17 | an | 1/1/2/2/2 | 8 | A |
| F09Q18 | an egg | 1/2/2/2/2 | 9 | L |
| F09Q19 | I have an egg. | 2/2/2/2/2 | 10 | M |
| F09Q20 | I can see a box. | 2/2/2/2/2 | 10 | N |
| F10Q01 | a | 1/1/2/2/2 | 8 | A |
| F10Q02 | the cat | 1/1/1/2/2 | 7 | I |
| F10Q03 | I can see a cat. The cat is near the door. | 2/2/2/2/2 | 10 | O |
| F10Q04 | There is a cat at home. | 2/2/2/2/2 | 10 | M |
| F10Q05 | I can see a bed. The bed is near the door. | 2/2/2/2/2 | 10 | P |
| F10Q06 | the book | 1/1/1/2/2 | 7 | I |
| F10Q07 | a park | 1/2/2/2/2 | 9 | F |
| F10Q08 | I have a book. The book is new. | 2/2/2/2/2 | 10 | O |
| F10Q09 | I have a very new book. | 2/2/2/2/2 | 10 | M |
| F10Q10 | I can see a park. There is a tree in the park. | 2/2/2/2/2 | 10 | P |
| F10Q11 | a | 1/1/2/2/2 | 8 | A |
| F10Q12 | a small bag | 1/2/2/2/2 | 9 | F |
| F10Q13 | I have a toy. The toy is in the bag. | 2/2/2/2/2 | 10 | O |
| F10Q14 | I have a toy. | 2/2/2/2/2 | 10 | M |
| F10Q15 | I can see a park. There is a dog in the park. | 2/2/2/2/2 | 10 | P |
| F10Q16 | a | 1/1/2/2/2 | 8 | A |
| F10Q17 | the | 1/1/1/2/2 | 7 | I |
| F10Q18 | I have an apple. The apple is red. | 2/2/2/2/2 | 10 | O |
| F10Q19 | I have an apple. | 2/2/2/2/2 | 10 | M |
| F10Q20 | I can see a classroom. There is a desk in the classroom. | 2/2/2/2/2 | 10 | P |
| F11Q01 | a | 1/1/2/2/2 | 8 | A |
| F11Q02 | the book | 1/1/1/2/2 | 7 | I |
| F11Q03 | I have a book. The book is old. | 2/2/2/2/2 | 10 | O |
| F11Q04 | I have a very old book. | 2/2/2/2/2 | 10 | M |
| F11Q05 | I can see a bed. The bed is in the room. | 2/2/2/2/2 | 10 | P |
| F11Q06 | a | 1/1/2/2/2 | 8 | A |
| F11Q07 | the box | 1/1/1/2/2 | 7 | I |
| F11Q08 | I can see a box. | 2/2/2/2/2 | 10 | M |
| F11Q09 | the box | 1/1/2/2/2 | 8 | G |
| F11Q10 | I can see a tree. The tree is big. | 2/2/2/2/2 | 10 | P |
| F11Q11 | a | 1/1/2/2/2 | 8 | A |
| F11Q12 | a | 1/1/2/2/2 | 8 | A |
| F11Q13 | I can see a book. The book is on the desk. | 2/2/2/2/2 | 10 | O |
| F11Q14 | a book | 1/2/2/2/2 | 9 | F |
| F11Q15 | I have a book. The book is new. | 2/2/2/2/2 | 10 | P |
| F11Q16 | a | 1/1/2/2/2 | 8 | A |
| F11Q17 | a | 1/1/2/2/2 | 8 | A |
| F11Q18 | I can see a shop. The shop is small. | 2/2/2/2/2 | 10 | O |
| F11Q19 | I can see a toy shop. | 2/2/2/2/2 | 10 | M |
| F11Q20 | I can see a window. The window is near the door. | 2/2/2/2/2 | 10 | P |
| F12Q01 | a | 1/1/2/2/2 | 8 | A |
| F12Q02 | a dog | 1/2/2/2/2 | 9 | F |
| F12Q03 | I can see a dog in the park. | 2/2/2/2/2 | 10 | M |
| F12Q04 | a dog | 1/2/2/2/2 | 9 | L |
| F12Q05 | I can see a park. There is a tree in the park. | 2/2/2/2/2 | 10 | P |
| F12Q06 | a | 1/1/2/2/2 | 8 | A |
| F12Q07 | a | 1/1/2/2/2 | 8 | A |
| F12Q08 | I can see a book. The book is new. | 2/2/2/2/2 | 10 | O |
| F12Q09 | I can see a book on the desk. | 2/2/2/2/2 | 10 | M |
| F12Q10 | I have a bag. The bag is blue. | 2/2/2/2/2 | 10 | P |
| F12Q11 | a | 1/1/2/2/2 | 8 | A |
| F12Q12 | a | 1/0/2/1/2 | 6 | B |
| F12Q13 | I can see a book. The book is old. | 2/2/2/2/2 | 10 | O |
| F12Q14 | I can see a book in the shop. | 2/2/2/2/2 | 10 | M |
| F12Q15 | I can see a bag. The bag is small. | 2/2/2/2/2 | 10 | P |
| F12Q16 | an | 1/1/2/2/2 | 8 | A |
| F12Q17 | an | 1/0/2/1/2 | 6 | B |
| F12Q18 | I have an apple. The apple is red. | 2/2/2/2/2 | 10 | O |
| F12Q19 | I have a bag. | 2/2/2/2/2 | 10 | M |
| F12Q20 | I can see a bag. The bag is blue. | 2/2/2/2/2 | 10 | P |

- 集中改善候選：① 5題四輪Guide/You（含F01Q02、F02Q17、F03Q11、F12Q12/Q17）統一6分，先導學對話角色/first reply，不以答冠詞同時測多項未知指令；② 24個 Reading 第二次指涉/同物辨識活動使用兩句或辨識語境，其中含反覆 easy to see，評為I類有改善空間（本輪24題），優先改善語境功能或教學示範，不把固定carrier重複當作語法錯誤，改句須有來源與驗收；③ first/second mention、noun phrase、error等術語以既有導學頁/非評量例子先學習，不泄漏下一題答案；④ 12道雙句口說未明示同物冠詞指涉，原始目標仍需回讀，不能依體驗分數直接改題；⑤ 學生真正提示需求、正確率、時間、遷移保留未測，Pre-Learning實際PDF未取得。保留詞序重組作為有提示練習，不能算獨立冠詞選擇。低分題集中在指令和重複的語境負荷，先試導學改善，不批量重生成。
- GPT-6.2 自我稽核：AUD01/02/03/06/07/08 PASS scoped（原教材、既有rubric、來源與歷史決策；不新增治理或平行系統）；AUD04 PASS scoped（已逐題閱讀與模擬作答，未用正式答案鍵核對、未做音訊或獨立人工評估）；AUD05 NOT_TESTED（真人學習效果）；AUD09 PASS scoped（分數是體驗判斷而非學生能力或正式准入）；AUD10 本輪Markdown寫入與精確回讀後PASS、CI與main合併另據實；Form03原始嚴格排版FAIL及待核准狀態保留。無教材、資料庫、程式或權威變動。
- NEXT_SHORT_STEP：集中檢視低分題並用既有Pre-Learning導學進行前後比較候選（需核准具體修改才改教材）；教材正式結案主線仍為 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。此次「下一輪」僅核准逐題體驗，不視為排版例外或最終人工核准。

## 18. 追加交握｜PT-R14｜2026-12-04｜Unit01 30低分位置集中改善設計與條件式複評

- 使用者「下一輪」，承接 PT-R13 的30題改善設計及重評；本輪是唯讀、候選文本試行，非修改正式題庫或重新發布。讀取 PR744 d6a86ab3643fb04df3119b449cafa507f9db5221 的 PT-R13 原始評分與 PT-R12 rubric、PT-R11 導學、PT-R08 外部標準及 PT-R09/10 紀錄規則。原 CI47266678916 completed/success（metadata）。保持 PR741 原始 Form03 FAIL 和人工核准未決。
- 實際來源：開啟上傳 R2R1 ZIP U01_Canonical23_ExactHead_Result_20261204_103952_911123.zip，SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1，CRC clean；12 HTML 中精確回讀30個低分位置。核對 D0 原始 accepted R4 replay 的 student_form.activities 及 scene_ref_id，另讀 D0 approved capacity reconciliation source identity（3805 sentence pool 的來源身份，不代表取得全部正文）。30位置=20個不同 stimulus+prompt：5對話/3組、24 easy to see/16組、1 room/1組。原題仍完整，無新答案鍵、無新正式教材檔。
- 原則：僅依 PT-R12 固定 C/P/N/S/T 量表進行候選文本複評；未改的210題沿用舊評分，不重新測試。不能以形容詞出現在原教材就推定場景事實正確。PT-G14 要求來源、場景、題型與任務功能保存；新增事實須經精確 scene authority/approved sentence asset 及語意驗收，禁止直接改 source-bound content。以下只供審閱/試教，不是 canonical admission。現有研究依據（PT-R07/08/11）為 Cambridge 1Us.01、Bell modelling/scaffolding、WIDA cohesion；本輪未新增外部研究或取得原始學習證據。
- A組對話：F01Q02/F12Q12（small bag）、F02Q17/F03Q11（park）、F12Q17（apple）。原四輪 Guide/You 及三選項、唯一空格全保留；候選顯示改為每個角色單獨一行，原指令 "Choose the article for the first mention in the first reply." 改為 "Choose the article in the first answer. You are talking about this item for the first time." 不給冠詞答案、不刪後兩輪。以相同 rubric 先評 C2/P0/N2/S1/T2=7（原6），P0仍保留因四輪及多個句型需理解，改善僅指令與可讀性，實際排版尚未渲染。導師先用不同物品示範角色、first answer/first time，再讓學生無提示做原題；示範不使用評量題的同一答案或直接排除選項。候選指令語言理解仍需試教，不能宣稱兒童負荷已降低。
- B組24題：保留第一句、原第二句名詞/冠詞/空格、原題型/指令/選項及預期答案；只以已出現在 Unit01 Forms 的形容詞替換 "easy to see"。本輪程式驗證24/24 精確替換範圍、空格數量不變；候選第二句（含空格）沒有在同一Form的其他活動全文出現。此為有限的字串檢查，非正式 answer-leak、語意、source lineage 或完整 regression PASS。big/small/new/old/blue/red 都在12 HTML 題面出現；原 Pre-Learning payload 亦含六詞。下表所描述的顏色、大小、新舊是未驗證的場景事實，不是已核准事實；必須先查對各 scene exact authority，若無對應事實則保留原句或另提正式修訂，不得自動通過。原 first/repeat 同物指涉之題目不轉成描述形容詞的考題。

| 位置 | 保留第一句 | 候選第二句 | 原始 scene_ref_id（同前綴簡列） | 原→候選分 |
| --- | --- | --- | --- | --- |
| F04Q02, F09Q01 | There is a desk in the classroom. | The desk is big. | U01-MA-SCH-01/05 | 7→8 |
| F04Q06, F08Q11 | There is a window in the shop. | ___ window is big. | U01-C4-TOY-SHOP; U01-MA-SHOP-04 | 7→8 |
| F04Q16, F06Q06, F08Q17 | There is a room at home. | ___ room is small. | U01-MA-HOME-03/05; U01-C2-HOME-TOY-BOX | 7→7 |
| F05Q02, F08Q06 | There is a book in the classroom. | The book is new. | U01-MA-SCH-02/04 | 7→8 |
| F05Q07 | There is a book in the shop. | The book is old. | U01-MA-SHOP-01 | 7→8 |
| F05Q16 | There is a door at home. | ___ door is blue. | U01-MA-HOME-04 | 7→8 |
| F06Q11, F08Q02, F09Q12 | There is a tree in the park. | ___ tree is big. | U01-MA-OUT-01/06; U01-C5-PARK-BIRTHDAY | 7→8 |
| F07Q07, F10Q17 | There is a door in the classroom. | ___ door is blue. | U01-MA-SCH-03; U01-C1-CLASSROOM-BAG | 7→8 |
| F07Q11 | There is an egg in the shop. | The egg is small. | U01-MA-SHOP-03 | 7→8 |
| F07Q16 | There is a bag at the picnic. | The bag is blue. | U01-MA-FOOD-01 | 7→8 |
| F09Q06 | There is a cat in the park. | The cat is small. | U01-MA-OUT-02 | 7→8 |
| F09Q16 | There is a box at the picnic. | The box is big. | U01-MA-FOOD-02 | 7→8 |
| F10Q02 | There is a cat at home. | The cat is small. | U01-MA-HOME-01 | 7→8 |
| F10Q06 | There is a book in the park. | The book is old. | U01-MA-OUT-04 | 7→8 |
| F11Q02 | There is a book at home. | The book is new. | U01-MA-HOME-02 | 7→8 |
| F11Q07 | There is a box in the park. | The box is red. | U01-MA-OUT-05 | 7→8 |

- B組複評：21個位置的候選 C1/P1/N2/S2/T2=8（原7，僅N+1）；3個 room at home 位置仍 C1/P1/N1/S2/T2=7，因第一句仍空泛。分數僅在假設候選事實合法時的文本品質判斷；未核准、未渲染或測量改善效果。C組 F01Q06 保持 "There is ___ room at home."、原選項及原7分；優先用實際房間圖片/指向來導學，不為提高分數任意換場景或增加形容詞/新語法。三個B組房間位置也待同一原始語境查證；導學可以先進行，但無證據不能提高評分。
- 條件式數值：原30題205/300（5×6+25×7）；候選231/300（5×7+21×8+4×7）；+26分，平均6.83→7.70。以210題原分保留計算，整體反事實預估2128→2154/2400，8.867→8.975/10，低分位置30→9；非實際發布版本或學生效果。5對話仍7分，4房間相關仍7分；不因本輪已寫候選便宣告30題全修好。原正式基準仍2128/2400。
- 驗收設計：先核對16組候選的原始 scene facts / approved sentence identity / target pattern 及同Form cross-card cue；無權威正文則標 SOURCE_FACT_NOT_VERIFIED，留待正式修訂里程碑。A組指令可在現有Pre-Learning加入非同題示範，不改作答鍵；若要正式改教材，保留各 item/task family/scene/option/answer 與 Canonical23 已核准提示隔離，另核准、重新語意審查、生成成品及 regression/CI。比較同一 rubric 下的候選分數與實際學生無提示作答、提示次數、錯因及隔次遷移；不把模型分數提升當作學習證據。12雙句Speaking原有RECHECK不納入30題變更。210高分題KEEP，不新建教材平台。
- GPT-6.2 主動稽核：AUD01/02/03/06/07/08 PASS scoped（原紀錄、教育依據、原題與 bounded proposal）；AUD04 PARTIAL（候選文法/指涉表面可行，scene fact 及正式 source binding 未驗）；AUD05 NOT_TESTED；AUD09 PASS scoped（區分原始評分、候選反事實、真正學習證據）；AUD10 待本輪正式 Markdown 寫入與精確回讀，CI/merge 按實際 PR；同模型非獨立驗證。無正式題目、DB、renderer、authority 改動，無 A2 unlock。Form03 例外仍待使用者核准，不能以本輪批准代替。
- NEXT_SHORT_STEP：優先從已核准 scene/sentence 資產驗證24題候選事實並確定A組導學/指令處置；只批准有依據的最小範圍修改，保留不合格候選及歷史基準。教材原正式結案主線仍為 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。PR744 只含會議紀錄，不能把文件 CI 當教材改版驗收。

## 19. 追加交握｜PT-R15｜2026-12-04｜Unit01 低分語境之句庫復用與跨題隔離稽核

- 使用者「下一輪」承接 PT-R14 24個 easy-to-see 位置的來源核對；本輪僅查證、分流，不准入新句、改題或放寬原Canonical23條件。回讀 PT-R12–14、PT-G01/11/14/16 與既有會議紀錄。原 PR744 head f3f413aac61659028df44ecb22967a41829ac1e3，CI47271627044 completed/success（metadata）；本輪追加同一文件PR。
- 實際來源：本機 R2R1 ZIP SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1、CRC clean；原 D0 ZIP accepted R4 replay 正文與24個 activity scene_ref_id/選項逐項核對，原D0 approved capacity artifact source_identity 連到 U01SA05R2 3805 index。透過 Project Files 找回原名 unit01_full3805_sentence_pool_capability_index.json（file_00000000f4d08209ac9add3441812166），header 明示 U01SA05R2、3805 profiles、CAPABILITY_CLASSIFIED，索引可讀193051行。原始 bytes 無授權 materialization path，不能獨立重算原index SHA a4c33d7c2a460ad5a81397d7ab184b682bc456359fae7c286d168c352258835d；該hash僅 D0宣告。Drive 搜尋精確文件名無命中，其他命中為早期 whitelist/blacklist 或 candidate text，不當成當前正式index。未宣告全3805逐句重新語意審查。
- 精確索引搜尋（text 欄位）：The (desk|window|room|book|door|tree|egg|bag|cat|box) is (big|small|new|old|blue|red). 完整字串形式0；同名詞 is in/on/near 形式19；easy to see 形式0。19筆逐筆讀取 profile 的 sentence_id、text、ADMITTED、source_scene_ref、KNOWN_REFERENCE_TARGET、relation_capability；僅按確切文本形式計數，不推定語意近義詞不存在。與24原位置匹配必須同scene、同目標名詞、同指涉功能；9個位置有精確匹配，其餘15個在此19筆搜尋範圍沒有匹配（不是全庫容量不足）。GitHub committed [U01QB07 scene supplement](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/main/ulga/contracts/a1fs_v1_u01qb07_unit01_model_authored_scene_supplement.json) blob 0d397b8801066f4a6d36a9e8b4a73d41a87176d3；27 model-authored candidates descriptors 全空；9個精確匹配的事件、objects、relation 均一致。讀取 [canonical scene builder](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/main/ulga/builders/_u01qb18f_r2_canonical_micro_scene_authority_fullfix.py) blob 74a6c5726c8d2c99981d1c34cdd17f4558ddb2d1，確認 committed supplement 用於 scene_core 投影；未執行完整 runtime authority validator。5個canonical contexts之私人完整事實未全量驗收。PT-R14 24個形容詞候選均未建立正式新事實來源，不予採用；不把0個精確描述句解讀為全體形容詞都不合法。
- 下表為9個同場景/同物件的已核准位置句來源。Project index 行號為來源定位；未重算hash。保留原題第一句、選項及指涉目標；若改第二句可能增加位置片語負擔、加入未學名詞或提前展示後續答案，故仍需正式Lexical/Prerequisite/Source/Leak gate。檢查9/9實際Form內其他19張卡，候選完整第二句逐字（casefold）無重複；再檢查同場景其餘4題的實際題面，發現8個位置有同命題/後續產出支援風險，非8個已確認答案洩漏bug。唯一 F05Q07 暫列低風險候選，仍需正式檢查；不因精確文本來源即通過。

| 位置 | Scene ID | 已核准第二句 | Sentence ID | 索引起始行 | 同場景後續活動及處置 |
| --- | --- | --- | --- | ---: | --- |
| F05Q02 | U01-MA-SCH-02 | The book is in the bag. | U01-SENT-402E5FB674ADCE6E | 46940 | Q03 already presents A book is in the bag. / ___ book; same proposition exposure; no new literal full-card duplicate; HOLD_CROSS_CARD |
| F05Q07 | U01-MA-SHOP-01 | The book is in the bag. | U01-SENT-A269520F9BB63CEB | 121123 | Q08 noun phrase already uses book; Q10 speaks about bag; no later full sentence production explicitly targeting book in same scene; REVIEW_CANDIDATE (not admitted) |
| F07Q11 | U01-MA-SHOP-03 | The egg is in the box. | U01-SENT-CDCF391754BFB61D | 154351 | Q13 An egg is in the box. / ___ egg; same proposition exposure; HOLD_CROSS_CARD |
| F08Q06 | U01-MA-SCH-04 | The book is in the bag. | U01-SENT-1C29ABFD5F33C42D | 20442 | Q09 full sentence about a book in SCHOOL_BAG_AREA; candidate supplies usable answer; HOLD_CROSS_CARD |
| F09Q06 | U01-MA-OUT-02 | The cat is near the tree. | U01-SENT-DE5042CEA32A209E | 167043 | Q08 full sentence about a cat; Q09 A cat is near the tree. / ___ cat; Garden vs original park carrier also needs review; HOLD_CROSS_CARD |
| F10Q02 | U01-MA-HOME-01 | The cat is near the bed. | U01-SENT-0C1E3D54B723C466 | 8230 | Q03 connected sentences about cat, Q04 full sentence about a cat; HOLD_CROSS_CARD |
| F10Q06 | U01-MA-OUT-04 | The book is on the bench. | U01-SENT-814C81A2E914FA61 | 98096 | Q08 connected sentences about book, Q09 a very new book sentence; bench lexical/prerequisite check pending; HOLD_CROSS_CARD |
| F11Q02 | U01-MA-HOME-02 | The book is on the bed. | U01-SENT-90EFDD9D23FA3249 | 109112 | Q03 connected sentences about book, Q04 a very old book sentence; HOLD_CROSS_CARD |
| F11Q07 | U01-MA-OUT-05 | The box is near the tree. | U01-SENT-09C2BE9F5845182E | 6721 | Q08 full sentence about a box; Q09 A box is near the tree. / ___ box; Garden vs original park carrier also needs review; HOLD_CROSS_CARD |

- 其餘15個位置（在19句精確搜尋中未命中同場景同目標）：F04Q02/Q06/Q16、F05Q16、F06Q06/Q11、F07Q07/Q16、F08Q02/Q11/Q17、F09Q01/Q12/Q16、F10Q17。保留原句；不替換target noun、不另加新場景、不同場景不能互相借用事实。9個精確命中中8個 HOLD_CROSS_CARD，1個 REVIEW_CANDIDATE，正式修改0/24；F05Q07是研究候選不是核准改題。此輪不重評候選分數或宣告改版；原基準2128/2400=8.867，PT-R14的2154僅反事實估計，尚未實現。
- 導學優先：5個Guide/You改為非同題角色分行示範（不修改評量）及4個room語境使用實物/圖像解說；使用已核准位置句做獨立的口說/指涉導學例子須選不同評量目標與場景或於評量後進行，避免提前背同一題答案。無新增題庫、素材或正式必過分數；停止反覆為提高模型分數改寫已驗內容。真人效果未測。
- GPT-6.2 稽核：AUD01/02/03/06/07/08 PASS scoped（真實來源查證、既有目的、有限候選，無全庫原始hash驗證）；AUD04 PARTIAL（9句admission/scene/target核對，正式改版lexical及cross-card gate未完成）；AUD05 NOT_TESTED；AUD09 PASS scoped（匹配不等於准入、歷史分數與Form03 FAIL保留）；AUD10正式Markdown寫入回讀後PASS。無教材、DB、renderer、CI workflow、正式評分變更。PT-R14的形容詞提案保留歷史，不自動轉為正式內容。原PR741待Form03例外與人審。
- NEXT_SHORT_STEP：停止在24道低分題上無限擴大研究，先保留原240題並完成既有Unit01結案；如另核准，優先實際導學試教（PT-R11）及單一F05Q07候選的正式隔離驗收，而非24題批量換句。教材主線 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。

## 20. 追加交握｜PT-R16｜2026-12-04｜Unit01 Pre-Learning 導學文字體驗與初次練習交握

- 使用者「下一輪」，承接PT-R15：保留240題，試行既有導學順序，不再追逐Forms分數。回讀PT-R11–15、PT-G01/09/11/13/14/16與會議持久化規則。原PR744 head 45b58ca28315b3272098b3c4521b1e6b069660b3、CI47273484339 completed/success（metadata）。本輪為GPT-6.2同模型體驗者、導師視角與稽核員的文字走查，非真人、非獨立模型、非真正盲測或因果實驗。
- 本輪來源重新開啟：[Pre-Learning V2 builder](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/main/ulga/builders/build_a1fs_ops_v1_unit01_prelearning_v2_fullfix.py) blob fc360246705fbf852678b930aa62ebfb55ae17f6（payload、七頁HTML、6 guided checks、2 guided production、1 independent transfer）；[原始 student builder](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/main/ulga/builders/build_a1fs_ops_v1_unit01_questionbank_student_package_phrase_to_sentence.py) blob 781f0748564d14bf5bfb0dab0a63ada3c5e7481b（8核心名詞與三冠詞規則）；[Visual Acceptance adapter](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/main/ulga/builders/build_a1fs_ops_v1_unit01_prelearning_visual_acceptance_fullfix.py) blob 95df85b51e99a26606e76bdbce9f55003376dabd（The ______ is in/on/near the ______.; corrected the explanation, child-facing Ready Check）。R2R1實際ZIP SHA256 cec9255241d9015c1676222723065d8c47d0e66e1ff9d651835841e3cbe6a6f1，CRC clean，renderer_output/html/Form01.html 20 activity cards，直接讀取Q01–05原題。ZIP內無Pre-Learning HTML/PDF；只能依builder與adapter正文作文字走查，不能宣告目前7頁實際視覺版、音訊或Windows列印驗收。
- 導學實際文字 walkthrough：① P1核心片語依原8詞 apple/bag/book/box/cat/desk/door/egg 作答 an apple, a bag, a book, a box, a cat, a desk, a door, an egg（8/8模型文字示例）；圖像辨識及發音未測。② P3依原例做 a book → a new book → an old book → a very old book；說明依冠詞後首音，不是最後名詞。③ P4依原三組例辨識同物 cat/cat、bag/bag、apple/apple，先a/an介紹，已知對象the；依visual adapter保留「常用」而非第一次必用a/an。④ P5–6依原題作答下表；用同PT-R12 C/P/N/S/T 0–2 rubric評估導學任務的設計適切性。該分數不與240題Form總分合併，不是實際學生正確率。⑤ Form01首場景按原題作答 an / a / a blue bag / an apple / This is a bag. 原有評分8/6/8/10/10=42/50，沿用不重評；模型文字答案與PT-R12一致，但未比對正式答案鍵。沒有在此宣稱完成真實聽說、記憶或轉移實驗。

| 導學位置 | 原始提示 | GPT-6.2文字作答 | C/P/N/S/T | 分 | 理由 |
| --- | --- | --- | --- | ---: | --- |
| P5-01 | 一顆蘋果 | an apple | 2/2/2/2/2 | 10 | P1已有示範，屬引導辨識 |
| P5-02 | 一個藍色的袋子 | a blue bag | 2/2/2/2/2 | 10 | P3已有示範 |
| P5-03 | 一本舊書 | an old book | 2/2/2/2/2 | 10 | P3已有聲音對比 |
| P5-04 | I can see a cat. ___ cat is near the door. | The | 2/2/2/2/2 | 10 | P4同句教過，屬回憶辨識 |
| P5-05 | a book → a new book → ? | an old book | 1/2/2/2/2 | 9 | 兩選項可推知old，但題面未明示下一步改用old；選項足以消除歧義，不是文法錯誤 |
| P5-06 | very + old + book | a very old book | 2/2/2/2/2 | 10 | P3明示very首音/v/ |
| P6-G1 | red + book | a red book → This is a red book. | 2/2/2/2/2 | 10 | 依worked example與已示範片語完成，非唯一句型 |
| P6-G2 | blue + bag | a blue bag → I have a blue bag. | 2/2/2/2/2 | 10 | P4已完整示範該句，不能稱新情境產出 |
| P6-IT | 選名詞、形容詞及句型 | a small box → I have a small box. | 2/2/2/2/2 | 10 | 模型選擇合法詞組與已有frame；是開放式但仍提供frame資源，不證明無提示遷移 |

- 導學活動設計評分 89/90=9.89/10（6辨識+2引導產出+1開放選詞/句型）。P1–4與P7只是內容走查，未給整頁虛構分數。P5Q05 建議導師口頭說明「把new換成old，再選冠詞」，不改正式頁面或選項。P6的Independent transfer仍允許挑選原frame，應稱有資源支援的自主組合而非已驗證的陌生情境遷移。
- 具體發現：① P1 VISUAL_CUES 將desk設定為椅子emoji（U+1FA91），可能造成桌椅混淆；這是程式層cue對應問題，實際PDF未取得，優先實物指認桌子，待原成品核對才正式改圖示。② P5Q05未明示old，輕度指令改善候選。③ Form01首場景Q01/Q04目標an apple已於P1/P5示範，Q02 a small bag已在P3，Q03 a blue bag已在P3/P5/P6提示，Q05可由P1 a bag及P4 This is frame組合。原學習設計是引導練習，重複示範合理，不是評量洩漏bug；但不能當作5道完全陌生的題或無提示遷移證據。若需要正式能力測量，改用其他未在該次導學展示過的既有合格題目，先檢查同目標、難度、提示與source，保留原Form題面不改。
- 家長/AI導師使用順序候選：先用書/盒/蛋等實物確認名詞，分段說完整片語；選書作聲音對比（a book/an old book/a very old book）；將已學片語放入This is/I have/I can see；用P4同物指涉原例；對話先解說Guide/You及first answer/first time（如需示範另選非當前評量物件或評量後示範），然後完成Form01首場景。若Q01/Q04卡住回P1；Q02卡住先辨角色及問答；Q03回P3/P6；Q05回P4句架；先口說再寫。每次記錄提示層級及實際錯因，下一次才用未展示的等值題檢查；未取得真人記錄前不宣告改善成效。保留現有P7查閱用途，不固定課數，不新增正式教學分數或平行教材。PT-R15九個已核准位置句保留作導學候選，未直接改題，不因教學而展示同次正式評量答案。
- AUD01/02/03/06/07/08 PASS scoped（既有教學目標、PT-R11–15及研究依據，重用原教材，無擴張）；AUD04 PARTIAL（9題文字與來源符合，desk visual cue疑義，未驗實際PDF/正式答案鍵）；AUD05 NOT_TESTED（無真人學習成效，模型無法移除先驗知識）；AUD09 PASS scoped（模型文字走查不等於能力測量，240題原基準2128/2400不變，原Form03 strict FAIL保留）；AUD10 本輪正式Markdown寫入及精確回讀後PASS；CI/merge以實際PR證據為準。無教材、程式、權威、評分、DB或renderer變更。本輪不再以多輪研究追求分數，建議結束導學設計研究，實際使用既有教材後收集真人學習證據。
- NEXT_SHORT_STEP：完成PR744文件驗收及main回讀（同輪的CI/merge證據引用固定head，不重複新增紀錄）；回歸 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。若要重新生成Pre-Learning成品或正式修改cue，另依明確授權及現有renderer驗收。此次「下一輪」不視為Form03例外或人工最終核准。

## 21. 追加交握｜PT-R17｜2026-12-04｜Pre-Learning 實際成品恢復預檢與正式結案邊界

- 使用者「下一輪」，承接 PT-R16 七頁成品最後視覺驗收及原 Unit01 結案。先回讀 main 1ae8df956e9aa5187f84bd6ef255b61ea5ae27cc 的 PT-R11–16 與會議紀錄，16輪完整。PR744 已 merged，postmerge CI [47276077528](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/47276077528) completed/success（workflow metadata）；正式文件修復與導學研究紀錄已入 main。
- 本輪實際查找：列舉 /mnt/data 下9個ZIP，逐個讀取archive inventory；未發現檔名含 prelearning/pre_learning/pre-learning 的entry，D0、R2R1、review及runner ZIP 均未提供具名導學成品。Project Files/Library 以 prelearning/pre-learning/Unit01 learner package 查找，只返回 Unit01 Closeout Summary 歷史文字檔；不當成PDF成品。Google Drive prelearning 精確搜尋無命中，Unit01搜尋找到 unit_01_closeout，實際列舉該目錄 https://drive.google.com/drive/folders/1IjQeSyqM71RHefEBXNXXJ1JCCd36jXqe 僅有 A1FS-V1_Unit01_Final_D0_Learner_PDFs_3cc9361d.zip（已在本地庫）。GitHub main recursive tree truncated=false，Pre-Learning 命中7條為builder、contract、validator及tests，無實際成品。上述是已查範圍，不代表使用者Windows或其他未檢索位置不存在PDF。
- 回讀現有 [Windows renderer](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/1ae8df956e9aa5187f84bd6ef255b61ea5ae27cc/ulga/builders/build_a1fs_ops_v1_unit01_windows_chromium_render_fullfix.py) blob 65fdfd06b2f8fb8ab2e6c38d6689d8ca6f45ef06，確認已有 prelearning.html 的7頁PDF契約；回讀 [local operator](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/1ae8df956e9aa5187f84bd6ef255b61ea5ae27cc/ulga/builders/build_a1fs_ops_v1_unit01_student_package_local_private_materialization_operator_readback.py) blob 483b6b0e92761999d1bce31c9cb1fe4dab7ce91a，learner/prelearning.html 為正式輸出入口，CLI依賴 disposable product root、approved content、search roots、Chromium、output root。未取得其全部本機權威輸入，不重造假資料或執行全套生成。若Windows原成品存在，先找 prelearning.pdf 或其他名稱相符PDF；僅需原PDF（最好連同同版 prelearning.html/student.css及原manifest），毋須再次執行12 Forms的BAT。
- 視覺驗收狀態 BLOCKED_MISSING_ARTIFACT。預定驗收：實際7頁、逐頁內容完整、圖示與單字對應（PT-R16 desk/椅子疑義）、選項與作答空間、字型與裁切、The in/on/near frame 與P5Q5、P6提示、P7查閱表；沒有PDF不能判PASS或給實際頁面分數。保留9導學活動文字評分89/90與240題基準2128/2400，不將此次查找當新體驗結果。無新教材修改、無重新生成、無新增治理。
- PR741 exact head 9c5e90dc1abd6cd5079843bd1eb4fea6fcd5dcf4，draft=true、mergeable=true、merged=false；Form03單一分頁差異仍待明確核准及最終人工驗收。Pre-Learning 成品研究不額外成為PR741發布條件。
- GPT-6.2 audit AUD01/02/03/06/07/08 PASS scoped（依歷史證據、查找實際成品、不擴張）；AUD04/05 NOT_TESTED（實際PDF及真人學習效果）；AUD09 BLOCKED visual artifact missing、原Form03 strict FAIL retained；AUD10 本輪正式Markdown寫入精確回讀後PASS，main採納以PR狀態為準。非獨立第三方。NEXT_SHORT_STEP = U01_PreLearning_ExistingArtifact_VisualReadback（需既有成品）及 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge（原主線）。停止重複搜尋同一批資產，不另建runner或重生成240題。

## 22. 追加交握｜PT-R18｜2026-12-04｜Pre-Learning 遺失成品恢復審閱版

- 使用者回報「沒找到」。承接 PT-R17，停止重複查找，製作可直接審閱的七頁恢復版；由AI採取非canonical、獨立成品恢復方式，不視為正式教材改版核准。回讀PT-R16/17及PR745 head ea09386ceb553d1275a3429224916b82d845a68f；原CI47276649652 completed/success。保留Unit01 240題與原Form03嚴格FAIL，不變更QuestionBank或PR741。
- 本輪重新讀取 GitHub main 的 [Unit01 content contract builder](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/main/ulga/builders/build_a1fs_v1_razq01b_unit01_content_contract.py) blob 792ca25e6ba9001a125801b37046609c264b660d，取得16名詞、6形容詞的原文/中文/冠詞片語，21 instructional phrases及11 frames的定義。master builder明示同等分母及核准contract digest檢查；本輪未執行原contract digest gate。依PT-R16已回讀的V2 builder fc360246705fbf852678b930aa62ebfb55ae17f6、Visual Acceptance adapter 95df85b51e99a26606e76bdbce9f55003376dabd及原student builder 781f0748564d14bf5bfb0dab0a63ada3c5e7481b恢復七頁內容。D0 ZIP inventory及SQLite tables已檢查，未取得原Windows Pre-Learning實際PDF及全套原operator輸入。不是原始成品位元組恢復或原renderer精確replay。
- 實際產物 Unit01_PreLearning_Recovery_Review.pdf，382117 bytes，SHA256 cf6d96f24f8ec065e0ed62be6e91dbaa7ad1ba68cb3c2eaf64a6b284a7f78e1f。自行重建HTML/CSS，保留原8核心片語、16+6詞、3組指涉context、4個learner frames（含in/on/near）、6個guided checks、2個guided production、1個自主組合、4項Ready Check與reference。加入三項明示審閱候選：desk椅子圖示換為書桌SVG；P5Q5增加「把 new 換成 old，再選擇冠詞。」保留原兩選項；P6 Independent transfer改為「自主組合｜Independent combination」。另用較清楚的版面、恢復審閱版頁首標記，P7單欄表格取代原3欄排法；不新增canonical sentences/assessment items。原生成程式、資料庫、正式教材未變更。
- 實際渲染：本地Chromium 144嘗試匯出逾時（EGL/GPU initialization errors），改用WeasyPrint轉換重建HTML；成功輸出7頁A4。PyMuPDF逐頁讀取與渲染7/7，檢視全7頁縮圖（含核心圖示、表格、選項、作答線、頁尾）；文字bbox超出頁面0；P1 8 cue cards、P4 3 contexts、P5 6 questions、P7 16/6/5 rows核對。P7內容最大y=793.1pt，頁高841.9pt，未超頁；不聲稱Windows Chromium parity或原版正式驗收PASS。未執行真人試教，未重新評分240題；PT-R13基準2128/2400、PT-R16導學89/90原樣保留。審閱版PDF已在對話交付，GitHub此PR只寫紀錄，不宣稱PDF bytes已入repo。
- GPT-6.2 audit AUD01/02/03/06/07/08 PASS scoped（重用原教學內容、三項明示候選、未新增題庫）；AUD04 PARTIAL（恢復文字與頁面核對，原contract digest及原Windows輸出未驗）；AUD05 NOT_TESTED；AUD09 PASS scoped（恢復審閱版7頁視覺檢查，不替代canonical gate）；AUD10本輪Markdown寫入並精確回讀後PASS，CI/merge按實際PR狀態。非獨立第三方。下一步直接由使用者審閱/試教該PDF，無需再尋找原檔；如核准正式導學修改才走既有builder與Windows驗收。教材主線仍為 U01_Canonical23_Form03_PageVarianceOperatorDisposition_Then_FinalAcceptanceAndMerge。

## 23. 追加交握｜PT-R19｜2026-12-04｜核准導學審閱版之既有生成器改善

- 使用者「yes, 下一輪」，依前輪七頁恢復審閱版之確認，承接三項明示教學改善之實作。此為導學改進授權的範圍解讀，不將其視為PR741 Form03分頁例外或最終人工核准，亦不將不同渲染引擎整體版面變動一併核准。回讀PT-R16–18。PR745 exact head 1217fa758e80c854ead21c54ce3ecd05e04b8c5f CI47280052957 completed/success，單一紀錄文件；已squash merge main 09ed3fba862701d420d81545aa47b12d894f8af5，本輪以此固定base。
- 實際重開 Unit01_PreLearning_Recovery_Review.pdf，SHA256 cf6d96f24f8ec065e0ed62be6e91dbaa7ad1ba68cb3c2eaf64a6b284a7f78e1f，7頁；讀取P5/P6文字及原HTML的書桌SVG與七頁overview，確認三項候選與PT-R18一致。恢復版非原Windows成品。保留其教育內容，不將P7單欄或全版面獨立WeasyPrint樣式移植到正式renderer。
- 實作FullFix範圍：沿用既有 V2 builder（原blob fc360246705fbf852678b930aa62ebfb55ae17f6），desk cue 改為固定內嵌SVG（與審閱版同圖形，1em尺寸適應現有CSS，無外部圖資或動態HTML注入；其他cue照舊escape）；P5Q5補入原審閱版指令「把 new 換成 old，再選擇冠詞。」選項保持兩個；P6顯示名稱改為「自主組合｜Independent combination」，保留原任務及JSON key以維持schema。只變更原Pre-Learning builder、原V2測試及原Visual Acceptance測試與本會議紀錄。保留原視覺adapter、Windows renderer、7頁列印契約、22詞、21片語、11權威frames、4 learner frames、3 contexts、6辨識、2 guided production、1自主組合、4 readiness checks、全部474題與240 Forms、原評分及A2鎖。無新canonical素材、題目、資料庫、課程平台或CI規則。
- 新增回歸檢查：原fixture經既有V2 payload與HTML函數，確認desk唯一SVG、椅子不存在、8核心圖示、指令/兩選項、標題/原guide、原分母與7個print sections；測試非desk任意markup仍escape；原Visual Acceptance整合測試加驗三項呈現與7 sections。現階段是提交待驗，不能以新增assertion宣告pytest PASS或實際Windows PDF七頁。CI/merge依固定head回讀；正式成品需原Windows入口重新匯出或等同真實renderer驗收，禁止以review PDF取代。
- GPT-6.2稽核 AUD01/02/03/06/07/08 PASS scoped（原內容、明示三項改善、沿用既有教育依據與schema，無任務擴張）；AUD04 PARTIAL（原審閱PDF可見內容與程式變更一致，正式renderer及CI待驗）；AUD05 NOT_TESTED；AUD09 PASS scoped（不冒稱正式教材已發布、保留Form03 strict FAIL、分數2128/2400與89/90不變）；AUD10 本輪文件實際寫入及精確回讀後PASS。CI及合併狀態以PR證據為準。同模型非獨立第三方。
- NEXT_SHORT_STEP：驗收本輪固定head既有CI，通過後合併；再利用現有導學正式匯出入口驗收實際7頁（不重生成240 Forms）。原Canonical23 PR741仍需單獨的Form03例外與最終人工核准。停止延伸其他教材研究。

## 24. 追加交握｜PT-R20｜2026-12-04｜Pre-Learning 下游圖像契約 FullFix

- 使用者「下一輪」，承接PR746 CI驗收與合併；回讀PT-R19及相關歷史。原exact head 8a7ac2fb031acdd620fa4b18b468c18ee196a51b，Canonical Governance CI47280863183 success；English DB CI [47280863004](https://github.com/cobelinfuture-Kobel/English_Learning_DB/actions/runs/47280863004) failure，job144865843399實際日誌顯示3 failed/397 passed (98.87s)。失敗測試為 student_package_phrase_to_sentence、student_package_chromium_main_product_entry_acceptance、student_package_local_private_materialization_operator_readback。後兩者明確回報 learner_image_marker_present:<svg>（下游驗收鏈）。原PR未合併。
- 根因：PT-R19採用固定inline SVG，未完整核對原 [Student Package Validator](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/8a7ac2fb031acdd620fa4b18b468c18ee196a51b/ulga/validators/validate_a1fs_ops_v1_unit01_questionbank_student_package_phrase_to_sentence.py) blob cb5b337ecce72022b607b186a662385eb9ca3429；其IMAGE_MARKERS明確包含 <img、<picture、<svg、background-image、data:image。不能因圖示為固定內容便放寬契約。原測試只驗局部V2，未覆蓋下游禁圖像契約。保留原FAIL歷史。
- FullFix：同一PR、既有V2 builder固定desk cue改成純HTML span與CSS幾何書桌（桌面/兩桌腳/抽屜），不使用image、SVG、背景圖、data URI或外部資產；沿用1em尺寸、aria-label、固定token限定與其他cue escape。此是原核准圖示教學目的的等效實作，並非SVG逐像素復刻，實際成品視覺待驗。P5Q5及P6已核准內容不變；不改Validator、CI流程、renderer、題庫、資料權威或PR741。既有V2及Visual Acceptance測試增強五項禁止marker與桌形結構檢查；既有下游真實回歸仍須通過，未提前宣告。
- AUD01/02/03/06/07/08 PASS scoped（原目標/三項核准改善不擴張）；AUD04 PARTIAL（靜態文字/結構核對，實際七頁及圖示辨識待驗）；AUD05 NOT_TESTED；AUD09 PASS scoped（原CI failure、後續CI未完成如實保留）；AUD10 寫入本正式Markdown並精確回讀後PASS。此是同GPT-6.2自我稽核。原89/90與2128/2400不重評，無新正式成品。NEXT_SHORT_STEP：驗收同PR746最新固定head的兩條CI及下游回歸，通過才合併並正式匯出七頁。PR741例外及人審仍未核准。

## 25. 追加交握｜PT-R21｜2026-12-04｜Pre-Learning FullFix R1 合併與正式單獨匯出交付

- 使用者「下一輪」，延續PT-R20。回讀PT-R19–20及既有會議紀錄。PR746固定head 0beb3b2aed2e499e4a157aded60aeb3f3502896e；Canonical Governance CI47281672590/job144868534195 completed/success；English DB CI47281672633/job144868534338 completed/success，UNIT_FOCUSED、400 passed in 145.22s、CI_PYTEST_STATUS=PASS、CI_EXIT_CODE=0。原397/400三項下游失敗全數消除（最新impact-scoped suite），原失敗紀錄保留。
- 實際squash merge PR746 至 main 93da2ef7e5d7879d43cd3204bbd8973f26e4a5f1，PR merged=true；main 4/4檔blob與驗收head一致（V2 builder 51a31fed7bf86149bcf4b0c90eedd09c591d031b、V2 tests 3fc39b3191af0a600bfc2b91203058ea9eae6b14、visual tests 1d8316ea3840e8be6a6d8139524ee3204478af52、meeting e5266b8143d2140d53eeafe66d85f019637b3bab）。postmerge CI47283464615 English DB及47283464618 Canonical Governance皆completed/success（workflow metadata）。正式生成器三項改善已入main；原Validator不放寬、原474題/240 Forms未改。
- 成品驗收：CI run47281672633 artifacts=[]。本地原source未能下載執行（curl DNS失敗，raw URL亦無法取得），不能把PT-R18 WeasyPrint恢復審閱版當正式生成器輸出。核對原master._approved_contract（驗證核准digest/分母）、visual.install_fullfix、win.install_exact_seven_page_print_layout、student._prelearning_payload/_prelearning_html、acceptance.discover_chromium、win._run_browser_windows_safe及acceptance._pdf_page_count，均是既有正式函數。據此交付一次性Windows操作工具（非新正式模組或renderer）Unit01_PreLearning_ExactExport_Windows.zip，4774 bytes，SHA256 b9fab1ef5d719c68b8b335b070a4130ab44e5595d59e82d7f1af9af69cb64b69，三檔BAT/Python/README。需要既有Git checkout路徑、Python及原專案依賴、Edge/Chrome；缺固定commit才fetch origin main；以git archive隔離固定commit、核對7個blob、調用原contract digest gate及正式匯出函數；驗證三項改善、禁止marker、7頁及詞彙分母；輸出HTML/CSS/PDF/result.json及SHA；失敗亦輸出error.txt與result ZIP。不修改原工作檔案、不執行題庫生成、不讀私有題庫。匯出工具已在本地通過py_compile、--help、缺repo失敗路徑exit=1/FAIL_OR_BLOCKED ZIP CRC；尚未實際成功執行Windows正向路徑，不能宣告正式PDF交付或正式視覺PASS。工具ZIP由本對話交付，非宣稱已入GitHub。
- AUD01/02/03/06/07/08 PASS scoped（既有目標與原系統，未擴展教材）；AUD04 PASS scoped（400/400回歸及原核准改善已合併）／正式PDF視覺NOT_TESTED；AUD05 NOT_TESTED；AUD09 PASS scoped（保留失敗歷史，區分程式PASS與PDF待驗）；AUD10本輪正式會議紀錄寫入並精確回讀後PASS。原模型教材評分不變。PR741分頁例外及最終人審仍為獨立未核准事項。
- NEXT_SHORT_STEP = U01_PreLearning_ExactExport_Windows_Result_Readback：操作者解壓執行BAT並回傳U01_PreLearning_Export_*.zip（成功或失敗皆回傳），實際逐頁驗收正式PDF後結束導學改善。其後回原Canonical23結案，不重生成240題、不再研究新教材。

## 26. 追加交握｜PT-R22｜2026-12-04｜正式 Windows Pre-Learning PDF 實物驗收

- 使用者上傳 U01_PreLearning_Export_20261204_150148_237875.zip 並要求檢查。回讀PT-R16–21及PR747 exact head 005cac571b5f174e123764d45a7e3ed0e3be6a7b，原CI47284162076 completed/success；本輪只做成品驗收，不修改教材或生成器，不將上傳視為PR741例外核准。
- 實際ZIP 467655 bytes、SHA256 d6149b51758fe5e9e49aaf422ca8484f6793000407d286701baf55bccc8a86dc、CRC clean。含根目錄4檔及同內容子目錄副本（4/4逐byte相等）。result.json PASS_EXPORT_MACHINE_ONLY，commit 93da2ef7e5d7879d43cd3204bbd8973f26e4a5f1；7個source blob逐一與GitHub固定commit核對7/7相等。contract_sha256=114376e997275a5ac387d69a16d9d3304096605392c6928e49863d4214efbc29（匯出報告值，未獨立重執行contract gate）。HTML/CSS/PDF實際bytes及SHA與manifest 3/3相等；PDF 328254 bytes，SHA256 8e48686f177d265260310b28b9a6d5d7464d3e39c88bc1542cf65c6d9d307601。Windows Chrome158/Skia m158 metadata，minimal_windows 1次，2.422s，fallback=false；報告questionbank_modified=false/forms_generated=0/human_visual_review=PENDING，未獨立取得本機資料庫前後hash。
- 實際HTML：7 print sections、8 core cards、3 contexts、4 learner frames、6 guided checks、3 writing-step；desk固定span及top/兩leg/drawer存在。HTML/CSS五個禁圖像marker皆不存在；placeholder、PRELEARNING_READY、mastery均未出現。PDF PyMuPDF實讀7張A4（594.96×841.92pt），逐頁渲染7/7，檢視overview及P1/P6/P7完整圖、P2–5內容放大圖；全部文字非空span 430（58+71+32+54+32+54+129），出頁bbox 0。P1桌形正確、P5Q5有明示new→old且兩選項保留、P6自主組合標籤及3組作答線、P7 16名詞+6形容詞及5支援項均可見；三項正式改善 PASS。未見明顯缺字、截斷或重疊。此為GPT-6.2視覺檢查，非操作者human visual sign-off或真人學習測試。
- 發現實際易讀性殘餘：EXACT_SEVEN_PAGE_PRINT CSS正文10.5px=7.875pt，compact-table 9.2px=6.9pt。逐頁文字底緣 y=354.47/412.01/231.50/364.76/264.17/385.25/236.51pt（頁高841.92pt），僅上方約27.5–48.9%頁高有文字，下半頁大量空白；P7三欄表部分詞/中文換行；P6有書寫線但可擴大。原版為避免超頁做過度保守壓縮，七頁/內容通過不等同小學生列印易讀性最佳。定性判定 CONTENT_AND_MACHINE_PASS / VISUAL_READABILITY_REVIEW_REQUIRED；非原正式機器gate FAIL，也不新設國際教育硬門檻。建議只修原exact7 print CSS：正文可先試12–14pt、表格10–12pt、增大行距與卡片/書寫空間、P7採更易讀的排列；尺寸為待試版面目標而非官方標準。保留7頁、原詞/句/題/選項、禁止marker及所有Forms；需真實渲染逐頁驗證才能採納，不因增加字體直接宣告PASS。是否正式修版由使用者確認；不重開語意研究。
- AUD01/02/03/06/07/08 PASS scoped（真實成品、歷史核准與範圍維持）；AUD04 PASS scoped（三項內容改善及結構）/READABILITY_REVIEW_REQUIRED；AUD05 NOT_TESTED；AUD09 PASS scoped（區分機器、視覺、人工及學習效果，保留原Form03 strict FAIL）；AUD10本輪Markdown寫入回讀後PASS，CI/merge按實際PR。原評分2128/2400、89/90不變；無正式修改或新增教材。NEXT_SHORT_STEP = U01_PreLearning_Exact7_PrintReadabilityReview（如核准，只調整既有列印版面，原七頁內容KEEP）；原Canonical23 PR741分頁例外及人審仍獨立未核准。

## 27. 追加交握｜PT-R23｜2026-12-04｜Pre-Learning 七頁列印易讀性 FullFix

- 使用者「下一輪」承接PT-R22只修列印版面的建議；回讀PT-R21–22。PR747 exact head 7c06f56a371280c5279eb505c4c909f2214cab0a CI47288968337 completed/success，只有會議文件，已squash merge至main 7f17a001dbab6040388b4debb429ebcb78e2a97b；本輪不擴展至PR741、不重開語意研究。
- 實際重開使用者上傳 U01_PreLearning_Export_20261204_150148_237875.zip（SHA256 d6149b51758fe5e9e49aaf422ca8484f6793000407d286701baf55bccc8a86dc）。沿用其中 prelearning.html SHA256 21ac7f5d0f0330682722f4503da0bdf3bc49bee22ba894cf55e7b45fdfde75d3，逐byte不變；原student.css正規化換行後SHA256 ec134b6a9964a33637e6740f70735e4f2aaa12b662dac5d7cc0c7d666b5591c9。只替換原exact7 CSS block，保留其他CSS與HTML。實際本地Chromium144啟動逾時（15s，無PDF），改WeasyPrint68試印三輪，不聲稱Chrome等價。
- Trial1實際7頁但P7參考表 grid欄寬溢出，拒絕；Trial2將P7四個表改成全寬依序排列，7頁無出頁文字，P1中文仍靠近圖卡邊框；Trial3固定圖卡三欄40px/minmax(0,1fr)/100px並增加右內距，逐頁視覺複查。最終本地試印PDF trial3.pdf 384354 bytes、SHA256 3caa75ce3c71acead979b1d7444bc01d2751f201524d1c8b4d38061c15b463f0，7頁A4，出頁非空文字span 0，與原Windows PDF每頁去空白字元multiset一致7/7（不等同語意獨立驗證或跨renderer像素一致）。本地候選CSS SHA256 41fc5a665323f420eba040f9a058f1f62f7fe83cb4858b225781fb9836314173（LF正規化）。逐頁文字底緣占頁高改善為67.9/77.1/40.7/71.3/62.3/73.1/82.7%；P7保留16名詞、6形容詞、5支援列；P1正確書桌、P5明示指令、P6自主組合不變。正文7.875→12pt、表格6.9→10.5pt、圖示16.5→25.5pt、書寫線區塊15→27pt。這是專案版面目標，不宣稱官方教育規範。PDF已交付本對話供審閱，不宣稱正式Windows成品已更新。
- FullFix既有Windows renderer中EXACT_SEVEN_PAGE_PRINT_CSS（原blob65fdfd06b2f8fb8ab2e6c38d6689d8ca6f45ef06）替換為Trial3相同CSS block。保留原@page A4 8mm、七頁break規則、body:has(.prelearning-goal) scope、原renderer執行/失敗條件；只修改原exact7 print測試對應尺寸斷言，增加五項禁圖像marker、重複安裝冪等性檢查。原7頁與10頁拒絕測試保持。沒有改動任何英文、詞彙、題庫、資料庫、HTML生成器、Validator或CI路由。新測試尚待CI，正式Windows七頁及視覺需再次執行既有匯出工具（更新固定commit與source blob後）驗證。
- GPT-6.2 AUD01/02/03/06/07/08 PASS scoped（既有來源、核准目的、無擴張）；AUD04 PASS scoped（本地Trial3實際視覺/文字核對）／Windows NOT_TESTED；AUD05 NOT_TESTED；AUD09 PASS scoped（區分不同renderer及實際CI）；AUD10 本輪正式Markdown寫入與精確回讀後PASS，main狀態依PR。原89/90及2128/2400不重評。NEXT_SHORT_STEP：驗收固定head CI，通過合併，更新原Windows單獨匯出工具固定commit/renderer blob，再驗收正式七頁；若失敗只修實際列印原因，不新增內容。原PR741分頁例外及人工核准仍獨立待決。

## 28. 追加交握｜PT-R24｜2026-12-04｜七頁易讀性 FullFix 合併及正式匯出工具更新

- 使用者「下一輪」承接 PT-R23，回讀 PT-R22–23 原紀錄；PR748 固定 head deff9ef5a50a457d829551f8a3fbb9571a0c8241，Canonical Governance CI47294230982/job144909727952 completed/success，English DB CI47294231090/job144909728278 completed/success，UNIT_FOCUSED、400 passed in 133.17s、CI_PYTEST_STATUS=PASS、CI_EXIT_CODE=0。實際 squash merge PR748 至 main d42b359b309bf0560d257c7f6cf118505ce39cf9，merged=true，3/3 修改檔案 blob 回讀一致：Windows renderer a5bdf2e0a388557b0a70eb6342103ded90cd90f7、exact7 tests 2d51e1e37040c5061d02c4a0a61cb0ee7f55b81d、meeting a0a2c60c5dfe362411723e0b82959495e5403d43。postmerge CI 實查 [{"id":47297060266,"name":"English DB CI Readback","status":"in_progress","conclusion":null},{"id":47297060073,"name":"A1FS V1 Canonical Content Governance","status":"in_progress","conclusion":null}]，以當時狀態紀錄，不預報成功。無額外教材內容或程式修改。
- 實際重新開啟上一版 Unit01_PreLearning_ExactExport_Windows.zip（4774 bytes，3檔），讀取原 BAT/Python/README。基於 PT-R22 已驗的成功 Windows 路徑，不新建匯出流程：BAT bytes 完全相同，Python 僅將 COMMIT 93da2ef7e5d7879d43cd3204bbd8973f26e4a5f1 換為 d42b359b309bf0560d257c7f6cf118505ce39cf9，及 Windows renderer blob 65fdfd06b2f8fb8ab2e6c38d6689d8ca6f45ef06 換為 a5bdf2e0a388557b0a70eb6342103ded90cd90f7；其餘6個 blob 原樣。7/7逐一從固定 GitHub commit 讀取比對相等。Python 反向替換兩識別值後與上一版逐byte相同。README 更新版本及驗收邊界。新 ZIP Unit01_PreLearning_ExactExport_Readability_Windows.zip，4877 bytes，SHA256 37b64ebdfe27d577cbe96c3ae90ab0569c6ed82259fa386de424583e634c88e9，3檔 CRC clean；本地 py_compile、--help、缺repo fail-closed exit1/FAIL_OR_BLOCKED/result ZIP CRC 均實測通過。新版正向 Windows 執行及實際PDF尚未取得，不能以原成功或本地 WeasyPrint 試印替代本版正式視覺驗收。ZIP 本對話交付，未寫入GitHub binary。
- 程式仍使用原核准 contract、Git archive 隔離及7頁 Chromium gate；不 checkout/reset 或修改工作檔案，不生成 Forms，不讀私有題庫。正式匯出仍輸出原 HTML/CSS/PDF/result.json；操作者解壓新版ZIP執行 EXPORT_PRELEARNING_WINDOWS.bat、輸入同一 Git checkout 路徑，上傳新 U01_PreLearning_Export_*.zip（成功或失敗）。不需重跑240題。
- GPT-6.2 AUD01/02/03/06/07/08 PASS scoped（原研究/教學目標、核准版面、重用已成功操作工具，不擴張）；AUD04 PASS scoped（合併前400/400及7/7來源身份）／新版Windows視覺NOT_TESTED；AUD05 NOT_TESTED；AUD09 PASS scoped（保留原失敗紀錄，明確區分本地試印、正式程式與實際Windows成品）；AUD10 本輪Markdown寫入及精確回讀後PASS。原2128/2400、89/90不重評。NEXT_SHORT_STEP = U01_PreLearning_Readability_Windows_ExactExport_Result_Readback：只驗新版正式七頁、原HTML文字完整、較大字體與作答區、無裁切/重疊；完成後結束本導學改善，PR741例外與最終人審仍獨立待核准。

## 29. 追加交握｜PT-R25｜2026-12-04｜新版匯出 Git fetch 網路阻斷

- 使用者回傳新版匯出工具 console：本機缺固定commit d42b359b309bf0560d257c7f6cf118505ce39cf9，工具正確進入 git fetch origin main，HTTPS Recv failure: Connection was reset，exit128；工具總exit1並宣告產出 U01_PreLearning_Export_20261204_163643_844745.zip。尚未到生成器或瀏覽器執行，不能判定新版PDF內容或版面FAIL。網路重設的具體原因未隔離。
- 實際收到的附件 U01_PreLearning_Export_20261204_150148_237875(1).zip，467655 bytes，CRC clean，SHA256 d6149b51758fe5e9e49aaf422ca8484f6793000407d286701baf55bccc8a86dc，與PT-R22舊成功ZIP完全一致；result.json commit 93da2ef7e5d7879d43cd3204bbd8973f26e4a5f1、PASS_EXPORT_MACHINE_ONLY、7頁。不是本次失敗ZIP或新版成品，不重複宣告新版視覺驗收。
- 回讀 PT-R24、PR749 head 05e2a9881cdb952ddddf724198c52ab7844e237e CI47297315458 completed/success；PR748 postmerge CI47297060073/47297060266 均completed/success，固定新版commit renderer blob a5bdf2e0a388557b0a70eb6342103ded90cd90f7仍一致。保持既有匯出工具與來源身份驗證，無教材、程式或驗收條件變更。建議先於PowerShell用一次性 git -C <repo> -c http.version=HTTP/1.1 fetch origin main，成功後 cat-file -t <pinned commit> 必須返回commit，再執行原新版BAT；不改全域Git設定，不reset/checkout，不關閉TLS驗證。HTTP/1.1僅為可逆排查，不保證修復；若仍失敗，回報新錯誤及正確失敗ZIP，才評估不依賴fetch的離線版面試印（不能冒稱exact commit正式驗收）。
- AUD01/02/06/07/08/09 PASS scoped；AUD03/04本輪N/A（網路操作排查，無教學內容變更）；AUD05 NOT_TESTED；AUD10 本輪正式Markdown寫入回讀後PASS，CI/merge按實際PR。STOP_REASON=OPERATOR_GIT_FETCH_NETWORK_RESET；MAINLINE_DISTANCE=1（導學正式新版PDF待驗）；NEXT_SHORT_STEP = U01_PreLearning_Readability_Windows_ExactExport_Result_Readback。原PR741結案例外與人審仍獨立待決。

## 30. 追加交握｜PT-R26｜2026-12-04｜再匯出版本身份不符

- 使用者上傳 U01_PreLearning_Export_20261204_165609_941484.zip 並詢問是否正確。實際ZIP SHA256 bbad1ea474780cecde8be48c222b2a208d0973f0bc690dad4f4d5232af80605b，CRC clean，4檔；manifest 3/3 SHA256及bytes一致。result.json PASS_EXPORT_MACHINE_ONLY、7頁、Chrome Skia/PDF m158、2.25s，但commit 93da2ef7e5d7879d43cd3204bbd8973f26e4a5f1、renderer blob 65fdfd06b2f8fb8ab2e6c38d6689d8ca6f45ef06，均為PT-R22舊版。HTML SHA256 21ac7f5d0f0330682722f4503da0bdf3bc49bee22ba894cf55e7b45fdfde75d3、CSS SHA256 ec134b6a9964a33637e6740f70735e4f2aaa12b662dac5d7cc0c7d666b5591c9 與舊版相同。PDF SHA256 b93a0f8a8dd8edcfb2d802a7427b4a766670bea9e4c0644b96e5e9eff05fa87d，實讀7頁，逐頁文字底緣與原舊版一致，正文10.5px/表格9.2px，未取得改善版。不是PT-R25完全重複ZIP，而是舊commit重新成功匯出。可能選錯舊匯出目錄，未證實操作者實際執行路徑；亦未證實新版commit已fetch成功。
- 回讀PT-R24–25及PR749 head 444f045846f1c5aec62df1ca4e1a1ba542f0ada3，CI47299452691 completed/success。實際再次核對已交付 Unit01_PreLearning_ExactExport_Readability_Windows.zip SHA256 37b64ebdfe27d577cbe96c3ae90ab0569c6ed82259fa386de424583e634c88e9、CRC clean，Python確實固定 d42b359b309bf0560d257c7f6cf118505ce39cf9 與 renderer a5bdf2e0a388557b0a70eb6342103ded90cd90f7，BAT以自身目錄Python執行。保持工具不變；建議明確解壓新版到不同目錄、先 Select-String 核對 COMMIT，再執行該目錄BAT並回傳新版結果。無教材或程式修改，不將舊版機器PASS冒充新版視覺PASS。AUD01/02/06/07/08/09 PASS scoped；AUD03/04 N/A（版本排查）；AUD05 NOT_TESTED；AUD10 寫入及精確回讀後PASS。MAINLINE_DISTANCE=1；NEXT_SHORT_STEP=U01_PreLearning_Readability_Windows_ExactExport_Result_Readback。PR741結案例外仍獨立待決。

## 31. 追加交握｜PT-R27｜2026-12-08｜DeepTutor 借鑑之英文教學架構重建評估（PROPOSAL ONLY）

- 使用者詢問「若我打算，打掉重練，但是依照這個deeptutor來重新學習這套英文呢？」並附《DeepTutor：AI 個人化教學系統技術分析》404行。這是方向評估，非正式改變epic、廢棄資料或重建授權。回讀main d42b359b309bf0560d257c7f6cf118505ce39cf9之 ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md §2/6/9/10，及PR749 PT-R24–26；原Unit01新版Windows PDF仍未驗，PR741仍獨立未結案。不把新研究設為舊版結案條件。
- 外部來源：DeepTutor論文 https://arxiv.org/html/2604.26962v3 §2.1/2.4/4/5/Table2/Limitations（2026-07-09 v3）：SKG+DPM、270模擬互動任務、30知識庫/90模擬學生，平均3.91 vs 3.53、10.76%相對指標改善，非真實國小英文成效。官方 Cambridge Primary ESL 0057 https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-primary/curriculum/english-as-a-second-language/ 支持整合溝通技能；附件研究與程式不替代CEFR標準。間隔練習研究 Kim & Webb (2022) https://doi.org/10.1111/lang.12479（本輪確認書目，DOI全文開啟失敗，未採用未核實效應數字）。
- 實際GitHub回讀 DeepTutor 固定 commit 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6：deeptutor/learning/mastery.py blob 95d1e87b549a78138af735b21f66c74e455711a6（最近五次加權0.5/0.7/0.85/0.95/1，1、2次信心上限0.5/0.8）；learning/policy.py blob af06b9cc4d2fac93b3f3277b35edebc7726ae457（memory/procedure 0.9，concept/design定性；independent_outcomes排除提示與voided，gate_was_cleared保留曾達標事實，複習錯誤縮短間隔而非自動全部退回；可經void撤銷）；learning/scheduler.py blob 4685863c36b045a283b2ab002658b9965f130160（四類interval sequences及可調baseline，非校準FSRS）；learning/lesson_evidence.py blob cd34806a1dfc1e60a524b8030b13970d2f429bb8（來源與引文機器核對，適切性與事實驗證分離，缺口停止）；agents/question/pipeline.py blob ac903f9129694776f9a6cc608cd07c4c33db7240（Explore→Plan→Quiz及結構修復，不保證答案/英文自然度）。未安裝、未執行DeepTutor測試，不宣稱可直接移植成功。
- 提案：保留V1的CEFR/EGP/EVP/Cambridge權威、grammar/vocabulary/chunk/sentence/scene/questionbank與原核准身份、來源/先備及所有歷史失敗，改造學習運作層而非重建所有教材。Unit01 3805 sentence assets/474 runtime items/240 Forms/22詞/21教學片語/11 frames為歷史已確認基準，不重算或冒稱全庫當前狀態。先試原DeepTutor，不先fork或開發整個平台；將現有權威唯讀映射到英文知識點，固定課綱+自適應支援/速度/複習，原已審核題庫優先；動態題僅在缺口、經既有語言與來源驗收後使用。四種知識類型不能替代英文L/S/R/W技能矩陣；掌握度須區分辨識/獨立產出/陌生情境遷移/延後保留，並記錄提示層級、錯誤與來源。三次同場答對或AI判分不得自動等同CEFR掌握；90%為DeepTutor實作參數，非已核准英文門檻。只建議Unit01 a/an/the可行性小試（先備/聲音、形容詞首音、再次指涉、片語→句、延遲複習），以既有題為基準，實際學生證據尚無。先驗證DeepTutor能否匯入權威、保存原知識ID、限制來源與先備、取得作答紀錄、避免同題背答案，再決定使用原版/局部移植/停止。V1保留可回復，暫不寫正式程式、重生成24單元或更改正式門檻。
- AUD01/02/03/06/07/08 PASS scoped（架構提案與標準化目標相容，範圍變更待批准，來源已讀）；AUD04 NOT_VERIFIED（未生成/驗證新英文內容）；AUD05 NOT_TESTED（沒有實際學習證據）；AUD09 PASS scoped（原始碼存在、模擬研究、運行及真人成效分開）；AUD10 寫入及精確回讀後PASS；同GPT-6.2自我稽核非獨立第三方。僅追加本紀錄，不修改權威、題庫、生成器、CI、PR741或PR748。舊主線MAINLINE_DISTANCE=1（新版導學PDF，保留未驗）；新架構距離UNKNOWN，尚未立項。NEXT_SHORT_STEP（提案，需核准）= DT-EN-R01_Unit01_ReadOnly_PedagogicalFit_Trial；唯一動作是以原DeepTutor及Unit01權威做小規模可行性研究，先建立來源/接口與驗收映射，不批量重寫教材。

## 32. 追加交握｜PT-R28｜2026-12-08｜DT-EN-R01 DeepTutor 與 Unit01 唯讀相容性前置研究

- 使用者要求延續PT-R27並申請會議紀錄者及DeepTutor專家。分工：operator決策／核准；GPT-6.2架構師、DeepTutor技術研究角色、正式紀錄者、稽核員分別履行職責（同模型角色分工，非獨立外部專家或背景代理）。遵循AGENTS.md及ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md §10。解讀為核准DT-EN-R01研究與紀錄，不是正式替換epic、重建程式或學生資料上傳授權。
- GitHub回讀：main d42b359b309bf0560d257c7f6cf118505ce39cf9；PR749 OPEN，head da738f99c63537f636f73d5c579a5916cc4bc02e，既有紀錄blob 0501df16987926a0d8b7f1eb4a4e6db502849f92；main仍只至PT-R23，PT-R24–27在工作分支，不能宣稱已合併。PR741 OPEN，原導學新版Windows驗收及Canonical23獨立保持。沿用PR749同一會議文件追加，不開新PR、不改教材/程式/CI、不合併。
- Unit01基線實讀：product/a1fs_v1_2_1/release_evidence/u01sa06b_unit01_final_product_closeout.safe.json blob 286fb9b091f21d10f00fc8a4d5834d97f33a9647 lines 17–68；2026-08-21歷史驗收證據12 Forms/240活動/474 runtime items/3805句/185 distinct selected IDs，speaking_scoring_enabled=false，A2 locked。不是本輪重算或最新修訂已驗。ulga/builders/build_a1fs_ops_v1_unit01_prelearning_v2_fullfix.py blob 51a31fed7bf86149bcf4b0c90eedd09c591d031b lines 23–24,117–127,225–242,461–473,538–539：消費既有approved vocabulary/phrases/frames，4 learner frames與11 authority frames不同。S00 builder ulga/builders/build_a1fs_online_v1_2_u01e_s00_multistandard_denominator_and_lineage.py blob f42eec77e03108703bfa3ca93137be95b45255c2 lines 104–133,225–299：既有scope query及response_contracts/attempts/scoring_results，不能為新引擎重造authority。完整私有3805/474及canonical KP rows未取得正文，本輪不宣稱匯入或ID全量映射。
- 固定DeepTutor commit 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6，README L318–331,556–574,667,753–755,855,920–921：Windows preview、文件KB、GitHub/linked-folder sync、檢索eval、記憶及learner/guardian配置；README功能不等於實跑。優先隔離本機、唯讀核准資料的衍生文字包，不連整個私有repo、不開自動sync、不傳學生真實資料、不先fork。外部API/embedding需確認資料允許範圍及模型配置；ChatGPT訂閱不視為API憑證。
- 新技術發現1：deeptutor/learning/models.py blob c3a492fad1c99f624d0f724730f8b7b3e84efd86 L25–35,81–95,123–155：KnowledgeType memory/concept/procedure/design；KnowledgePoint有id/module_id/prerequisite_ids/topic_source_ids，但extra=ignore，無專屬canonical English ID或L/S/R/W、CEFR、M1–M5欄位；QuizAttempt有question_id、knowledge_point_id、result、independent、assistance_used、voided、timestamp及error_type，不能直接當英文細粒度評分與四技能掌握度。模型概念對應為候選，不是正式能力門檻。
- 新技術發現2：deeptutor/api/routers/mastery_path.py blob f5fddc335b87468a1989a8ab8a0d8a93a66f626f L191–212,257–291,310–362,609–667；POST /topics可提交預定modules、client_ref、prerequisite_refs、topic_source_refs而不必讓LLM自由生成課綱。topic_generation.py blob 29dc7f4cfa6e5dc5bf3b1bb3321f613b7acb2821 L300–440：新topic及新module/KP產生內部ID，僅既有且已證明隸屬ID可保留。故不能直接以canonical ID等於DeepTutor ID；client_ref可供關係解析，但未證實它會作長期映射保存。建議試教包外部唯讀mapping保存 canonical_kp_id、source_ref、source_digest、dt_path_id、dt_kp_id；以實際API回讀驗證，不用名稱模糊比對。objective_relations.py blob 87361ecb09169d9a6f8c662e4f256b88bd0b68a0 L72–127,131–158：檢查unknown/self prerequisite與cycle並解析refs；只是圖結構保證，並非英語正確順序或實際教學阻擋證明。topic_generation.py L193–236 KB grounding top_k=4且允許單一來源不可用時保留其他來源；需額外測試必需來源缺失是否停止，不能只用RAG命中宣告全量覆蓋。
- 試行驗收矩陣（專案候選技術條件，非教育研究量化門檻）：G1 以既有核准KP/先備/來源建立一個Unit01 topic，逐一回讀映射與邊，缺漏/歧義/循環拒絕；G2 核准句、片語及題目的原ID與來源hash可回查，必需資料缺失不得編造；G3 先用既有題，測a/an首音、形容詞/very、已知指涉與片語轉句，含正確合理變體、提示後作答、錯誤題void及獨立重測；G4 模擬錯因後是否只補弱點，提示不升格獨立掌握、先備未達不得進階；G5 重啟後可回讀作答、提示、錯因、複習與原ID，不混用測試及真實學生；G6 先比較既有Pre-Learning/QuestionBank與新導師文本試教，再決定原版、局部移植或停止。Listening/口說音訊真實評分另待測，文字轉錄不得冒稱語音驗收。M1–M5及90%不直接成為官方英語門檻，Retention為獨立時間證據而非必然最後一級。研究證據延用PT-R27，未新增未核實效果聲稱。
- 狀態：STATIC_INTERFACE_REVIEW=COMPLETE_SCOPED；CANONICAL_INPUT_FULL_READ=NOT_VERIFIED；DEEPTUTOR_INSTALL/RUNTIME/IMPORT/LEARNER_EFFECT=NOT_TESTED；V2_EFFECTIVE=false；V1_KEEP。AUD01/02/03/06/07/08/09 PASS scoped（唯讀研究與原規範一致；已明示限制）；AUD04 NOT_VERIFIED（未讀全量英語正文或驗新題）；AUD05 NOT_TESTED；AUD10以實際寫入回讀為準，同模型非獨立稽核。CI未驗，不冒稱合併或全域驗收。舊主線MAINLINE_DISTANCE=1（原導學PDF）；新研究剩唯一下一步 DT-EN-R01B_Unit01_AuthoritySnapshot_And_OriginalDeepTutor_SandboxProbe（先取得經核准的完整必要canonical KP/先備及小量已核准資產、固定版本本機隔離安裝及原版API實測；不改V1/不批量生成）。若無環境或私有輸入則明確報BLOCKED，不宣稱運行成功。

## 33. 追加交握｜PT-R29｜2026-12-08｜互動式語言習得與AlphaGo類比（DISCUSSION ONLY）

- 使用者補充「極簡種子輸入、環境回饋、動態難度、自由重組與試錯」，供DeepTutor研究參考；非新增實作或重建授權。AlphaGo早期版採人類棋譜監督學習及自我對弈強化學習；AlphaGo Zero本身沒有先模仿人類棋譜（Silver et al. 2017 Nature https://doi.org/10.1038/nature24270；2016版 https://doi.org/10.1038/nature16961）。語言學習是開放溝通，不能把兒童認知等同RL/MCTS或只以任務成功作掌握證據。
- 教育依據本輪查核公開書目與摘要/官方頁：Loewen & Sato (2018) https://doi.org/10.1017/S0261444818000125（input、meaning negotiation、output）；Nation (2007) https://doi.org/10.2167/illt039.0（四軌平衡，保留足量有意義輸入、明確教學與流暢度）；Lyster & Saito (2010) https://doi.org/10.1017/S0272263109990520（15課堂研究、827人，prompts效果大於recasts，兩者非互斥）；Spada & Tomita (2010) https://doi.org/10.1111/j.1467-9922.2010.00562.x（明確/隱性文法教學研究）；van de Pol et al. (2010) https://doi.org/10.1007/s10648-010-9127-6（依需要支援、撤除、責任移交）；2026兒童TBLT回顧 https://benjamins.com/catalog/tblt.21.05kim（16項PreK–6年級研究，不能推出本專案效果或固定3–5詞最適）；Cambridge A1 Movers https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/digital/movers/format/（聽指令拖放及圖片差異等官方任務形式，非教學成效研究）。不宣稱已讀所有全文。
- 候選教學契約：充分且可理解的輸入與示範→小型有目的互動→理解/自主產出→自然語意結果→必要時提示、自我修正、recast或短明確講解→變換情境再用→無提示評量及延後複習。3–5個新積木僅試行活動參數，不限制總輸入；i+1與ZPD作設計參考，非相同理論/固定難度公式。溝通成功與語言形式、獨立性、遷移、保留分開記錄；不以猜對、模仿、AI替學生完成、即時重說判定掌握。口語回饋時尊重意圖與情緒，非一律不糾錯。原例 I want more water please 為可接受英文，書面可加逗號；goed 為過度類推，不是本A1 Unit01評量目標。put/on/under等指令示例須另查先備，不把Unit04或未核准祈使句引入Unit01正式目標。
- 與既有架構對接：保留canonical Units/skills/KB/QuestionBank與Forms的標準化測驗用途；DeepTutor負責學習狀態、選擇與複習，互動任務由導師在核准範圍使用既有scene/assets，缺口才生成候選且須既有驗收。Unit01可試用已核准 I can see a/an... 與已知指涉進行雙方看不同資訊的物品描述（示例而非新canonical題），紀錄首次無提示輸出、溝通是否完成、冠詞形式、提示、後續獨立重測。利用PT-R28 G3/G4驗收，不新增模組或第七Gate，不改mastery公式、不宣稱真人效果。聽說實際音訊仍待測。
- AUD01/02/03/06/07/08/09 PASS scoped（討論及公開摘要對齊）；AUD04/05 NOT_TESTED（未生成正式教材/未試教）；AUD10以寫入回讀為準；同GPT-6.2非獨立第三方。PT-R28 runtime gate仍0/6。只追加原PR749紀錄，無新程式或正式教材，CI/merge待查。NEXT_SHORT_STEP仍為 DT-EN-R01B_Unit01_AuthoritySnapshot_And_OriginalDeepTutor_SandboxProbe，不新增研究支線。

## 34. 追加交握｜PT-R30｜2026-12-08｜DT-EN-R01B 原始資產快照與原版安裝阻斷

- 使用者「下一輪」，續行PT-R28/R29原定Unit01唯讀快照與隔離實測，非V2正式重建授權。PR749 exact head ee0562a3068e516a8d683e226e06656e1c0446a1 OPEN，English DB CI 48080241781 completed/success（workflow metadata，未讀實際pytest日誌），base d42b359b309bf0560d257c7f6cf118505ce39cf9。只追加本紀錄，不改main/V1/PR741，不新增平行專案。PT-R29候選互動原則繼續納入G3/G4，不擴增任務。
- 實讀Google Drive既有 https://drive.google.com/drive/folders/1P7RApgNsBdgGvGob4hWudaWTdND9n76Y ，下載並在容器完整JSON parse：unit01_full3805_sentence_pool_capability_index.json (file id 1U4J1BZ0byM0mVLpLU0CoFrVNr28vsc55, 5181288 bytes, SHA256 a4c33d7c2a460ad5a81397d7ab184b682bc456359fae7c286d168c352258835d)；unit01_final474_rebind.json (1Z6cIHELvwniXj3lVX5AnAHJiMDS6mZUd, 1107025 bytes, SHA256 76a13d506af7b1a3f1032c109a518db10d0e20ebd162347681e43f9288c833ad)；unit01_sa05r2_full3805_and_474qb_readback.json (1rRI6bTid6XcJWUhFBgRagwz0JdEh64Is, 2070 bytes, SHA256 784fd13f53cfa495c256802b4d23a914b000979db86d09c07c51bcd7ba29b827)。實算3805/3805 unique、ADMITTED 3805，474/474 unique、BOUND 474；primary+antecedent+support非空參照544 occurrences / 289 distinct sentence IDs / missing 0，17種task angles。為歷史SA05R2快照，不宣稱2026-12最新題幹/評分。474綁定文件無完整題幹/答案/評分契約，原來源為 A1FS_Private_Outputs/RAZQ01E_LocalPrivateExistingQBContentRuntimeCanary/razq01e.approved.private.json；Drive精確關鍵字搜尋無結果，不能假設該來源不存在，仍待取得。原資料未修改。
- 實讀main核准Unit01 content contract ulga/graph/a1fs_v1_razq01b_unit01_content_contract.json blob 32ba2b6f9405783a5ed21354cec1991f551a7948，approval_v2 blob 6ecd658ae654517523a2d7f99285224f1ac1ad5b APPROVED_AS_RECONCILED，兩檔宣告digest一致114376e997275a5ac387d69a16d9d3304096605392c6928e49863d4214efbc29，未獨立重算原digest gate。2 core EGP rows、1 guided very row、7 deferred；16 nouns+6 adjectives、21 instructional phrases、11 frames。This is/I have/I can see/位置/be為受控支援，非所有後續文法已掌握。正式Unit01 unit_id GRAMMAR_ARTICLES_BASIC。runtime/sequence.json blob e13c70b4d14476cde900e91861db38aa8ba3ce03 Unit01=1；runtime/graph.json blob 6650c5de93e53850e4b32fe845b652c4d9af311a 73 nodes/152 edges，Unit01 capability:GRAMMAR_ARTICLES_BASIC（實際ID CAPABILITY:GRAMMAR:GRAMMAR_ARTICLES_BASIC）READING_WRITING；grammar_edges.json blob 2bdcfce507a9d48d459b3ba2008e46d45d53ddd7 原REQUIRES邊 Articles→This_is、Regular_plural→Articles，不把node語意/邊方向/受控句框誤當已驗細粒度學習順序。unit01_target_registry.json blob a6174a3f3381b917ec24d6d4e16b65a7d99a2219 是較早24活動投影：R10/S6/W8，KET prerequisite IDs非空0/24，不能代表最新474題或完整先備圖。正式micro-KP ID及依賴未全量證實，不建立新canonical ID。
- 發現資料metadata風險：原capability index中以 I can see 開頭、np_slot.char_start恰在動詞後且syntactic_role=SUBJECT共1261筆slot；This is 開頭同樣條件2229筆slot（機械前綴檢查，不是逐句語意全審）。例U01-SENT-07F90D25F8B71937 “I can see an apple.”之NP實為object；U01-SENT-1EB67EEC79567373 “This is an old book.”之NP為subject complement。需區分教學target角色與句法角色；不修改歷史檔，不把此欄用作試教診斷或全面判分，不開新修復支線。
- 原版執行阻斷：container Python3.13.5、Git2.47.3；deeptutor未安裝。實際curl codeload.github.com、raw.githubusercontent.com、git ls-remote github.com 均 DNS Could not resolve host，無法取得完整source checkout，未進入安裝/原版API/模型實測；不以connector靜態源碼讀取代替執行。回讀固定2f3eada2f7e756d8ff1efa0045722357b6ecd3a6 docs-for-dev/AGENT_SETUP.md blob 634e073fa292e5117273faa16c3f323fa52f022a L32–60,210–257及pyproject.toml blob d6b56f495a4b0ead2318951a4af3cfc3afa69f8c，Python3.11–3.14、CLI可略Node/npm，full requirements、editable、pip check；原版完整UI/模型/embedding待後續驗證。
- 實際交付一次性本機預檢包 DT_EN_R01B_Operator_Probe.zip 6696 bytes，SHA256 d64d4b7ad9fa647500c897bfcb3cc182360b466c63d1f1d2fb41e21ccd8492cf，5檔CRC clean（BAT、probe.py、README、snapshot.json、Unit01_sample_source.md）。7個從原3805選取的exact sentence IDs/text，6個可完整引用該子集的binding摘要、完整3來源SHA及統計；sample含冠詞首音、old/very old、既有cat前後文，不是新題或原題幹，未實際匯入。樣本選取為本輪技術試行決定，非課綱修訂。一次性工具建立新獨立目錄、固定commit fetch與HEAD驗證、venv、上游full requirements/editable、pytest、pip check、原test_models/test_objective_relations/test_policy/test_scheduler；不啟動server、不要求API key、不送出樣本或學生資料。成功/失敗都產證據ZIP；本地py_compile PASS、非Windows拒絕exit1及證據ZIP CRC PASS；正向Windows安裝與原始上游pytest NOT_TESTED。PASS_UPSTREAM_TESTS_ONLY不能代替G1–G6。工具與快照只在對話交付，不將私有資料/衍生樣本或臨時操作工具推入GitHub。
- AUD01/02/03/06/07/08/09 PASS scoped（來源/範圍/技術阻斷分開）；AUD04 PARTIAL（原資料結構與樣本確認、syntactic_role疑義隔離；未全量自然度審核）；AUD05 NOT_TESTED；AUD10以本紀錄寫入精確回讀為準；同GPT-6.2非獨立第三方。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED。原6個runtime gate仍0/6。STOP_REASON=SANDBOX_NETWORK_DNS_BLOCKED；REQUIRED_OPERATOR_ACTION=執行Windows隔離預檢BAT並回傳DT_EN_R01B_EVIDENCE_*.zip；NEXT_SHORT_STEP=DT-EN-R01B_OriginalDeepTutor_Windows_UpstreamProbe_Readback（同一milestone，不新增工程主線）。後續原版API、資料映射、互動試教才依實測續行。CI/merge以本次實際回讀為準，不冒稱已合併。

## 35. 追加交握｜PT-R31｜2026-12-08｜V2-R00 Source Inventory / 能力導向重新規劃核准

- 核准來源：使用者詢問「一定要unit24個單元嗎??? 保留原本所收集的資料(或者重新上傳), 重新規劃呢?」，就方案C與R00→R05提出「核准, 下一輪」。正式設計方向為不預設V2單元數、保留原始資料與V1、依兒童實際語言能力重新規劃；非刪除、覆寫、全部重新生成或立即上線授權。V1的24單元及原ID作歷史映射/覆蓋稽核，不作V2必經24章；先備仍須證據與驗證。A1+為專案內部細分，A2仍鎖；原V1 runtime、main、PR741、PT-R30試驗包均保留。DeepTutor改作候選技術，不決定課綱；Windows原版驗收仍待操作但不阻擋R01唯讀研究。PT-R29互動/輸入/輸出/修正/遷移/延後複習原則保留，不新增RL引擎。
- 現況實讀：main d42b359b309bf0560d257c7f6cf118505ce39cf9；PR749 OPEN、head ebde9c76537caf02288f7658ff1280ae26ec6c0b，meeting blob 5ee44780509837a51741da1ef3acbec7b19e2f63。main tree 3388 entries（含目錄，非檔案數），truncated=false；project file list 115 records（含歷史重複/對話交付）；Drive English_Learning_DB root 37 direct children、無續頁；KET_Data 8 direct children；raz_output_jsons 29 direct children，其中A-W 23級目錄。此為有界來源盤點，不宣稱全Drive遞迴/每個私有檔案內容/授權/最新版已驗。
- 沿用現有 ulga/graph/e4s_source_manifest.json blob 7a74db76ac27f0b3285807054b4300297f6c58ef（16 records，歷史 exists=true 3/false 13，不能當現況缺失數），summary blob 8f3026085c3001bc80f8a0abf16994439e5754aa；保留其 candidate-only/restricted-reference-only規則。此次僅在既有會議紀錄追加readback，不另建平行source manifest或改原權威。狀態定義：VERIFIED_BYTES=本輪檔案實讀與雜湊核對；LOCATED_METADATA=實際路徑/ID/歷史manifest可查但未全文重驗；VERSION_REVIEW=版本或語意待核；NOT_LOCATED=本次有界搜尋未找到、不等於不存在；PUBLIC_LOCATED=官方公開頁已確認。
- SOURCE INVENTORY（來源群組為本輪研究分類，不是新canonical ID）：
  - EGP VERIFIED_BYTES：grammar_profile/source/English Grammar Profile Online.xlsx；本地1106282 bytes，git blob 167a6fd314a4be4ce55e8955a2e32ad7c9f466ae 與main完全一致；SHA256 2d3f59db3192e322fc2308cae780ac389e1cf72f95c4cbdeaa087598a08bef36；Data 1223列含表頭、8欄，id/SuperCategory/SubCategory/Level/Lexical Range/Guideword/Can-do statement/Example；不將1222列視為A1總數。衍生 grammar_profile/json/grammar_profile.json blob 811a109b8308742856a675392f186dd6adf052eb 僅定位。
  - EVP VERIFIED_BYTES：vocabulary/source/English Vocabulary Profile Online.xlsx；705075 bytes，git blob 2a249bd4a4afae2f814129c6a23176a5f645d110 與main一致；SHA256 5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15；total(15696) 15697列含表頭、6欄、另21主題表，不把主題重複列當額外知識點。vocabulary/json/vocabulary.json blob f2194583cea4d6128b80fafec6c07df2bb2efe3b 僅定位。
  - NGSL+SFI VERIFIED_BYTES：vocabulary/source/NGSL+with+SFI+(31K).xlsx；3607018 bytes，git blob bac4048c4cc99d830ed042baca75e18dfe415efc 與main一致；SHA256 6d0da411fb88ee5577d11e72a368c717b9bce088590f6ae34e2d8d148afe6bf3；SFI adj used-range 80830×12（非有效詞彙數，不從檔名推斷31000）；Lemma/Wordlist/WL_SFI_Rank/SFI/U/D/F等。頻率僅優先序，不代表CEFR或兒童習得順序。三原始表均無需重上傳，本輪未查證當前官方網站最新版。
  - CHUNKS VERSION_REVIEW：本地JSON parse chunks 4546、equivalence groups 924、usage mapping 4546、generator-safe 3522。附件四git blob依序3dd49002909fdd4ef864404603180cab6ba656f9/a0bac813c3a33f8b08c4b329492ca484b2cae91a/8e83b868fe2f9833f5adfd17dc2d425fe6821552/8be73897174f552ce560cb9f56ec4c29226cc4c4；main chunk_profile/json/同名檔依序d74194d7d3f56c31cd960e0bc462ac208adac04d/7a47d131c0d3247491ac083144868b8f2017ce5d/9c658411a44950d58e1b6fd34a10be5154f6c034/7b7f51493e56dea15b5a7d2758b7cdfa72f90229，四對均非同byte；可能格式或內容差異，未做semantic diff、不猜新舊、不覆蓋main。chunk_extract_report.json blob 6775a0438e1449c7104c8af5e4fd7c3de7e3fb6e 記載EVP衍生4546 candidates、A1=78、A2=269等且WARNING，不把候選總數或safe標記直接視為全數兒童口語功能。後續R01按原EVP sense/來源識別及核准資料選擇。
  - CEFR PUBLIC_LOCATED：Council of Europe CEFR Companion Volume 2020（含Pre-A1及擴充A1）https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-companion-volume-and-its-language-versions ；descriptor search https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search 。尚未定位專案中原始離線PDF或逐descriptor映射；可用官方公開頁進行R01，不要求重傳。Cambridge public preparation https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/preparation/ ，另https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/preparation/ 。本輪只確認公開來源入口，未審PDF全文，不宣稱最新版PDF已收存。
  - CAMBRIDGE LOCATED_METADATA/VERSION_REVIEW：ulga/evidence/e4s_a1v1_m11a_cambridge_source_manifest.json blob 22a4ab25884cb7b42bbc998a8974c651dc0d07f0，四筆Drive PDF ID/名稱/size與搜尋一致：YLE wordlists 2018 1O9NrRY-IrXNPBoSnc5narXttkTRyGaGL（43頁歷史manifest）；YLE handbook 1rIZE1c9tJnXph6pgjxTEXdCatTc-aPYU（70頁，版年未確認）；YLE sample 2018 vol1 12XgoKnTruj56vO-UzHmskxdJfjHT01Su（98頁）；A2 Key for Schools handbook 1H4hvBObvjwQFwdA2R3thWlbMrZzqZWQv（64頁，版年未確認）。source package PASS_WITH_VERSION_WARNINGS；只重新定位metadata，不宣稱本輪逐頁/bytes SHA驗證；舊版對照官方當前入口，不直接發布原題或答案。KET/A2是能力終點/比較，不解鎖A2。
  - KET99 LOCATED_METADATA / raw NOT_LOCATED：ulga/reports/ket_comp_transcript_final_consolidation/final_source_manifest.json blob f588a28c9d993f8a3a6a15f7a643ed6ec8f754ed、final_validation_result.json blob fd2544fc7c93bba3a12460ed0925f73e8954287d，歷史99/99 P004–P102、64798 cues、84 regular/14 review/1 grand review、raw_srt_committed=false、normalized_text_committed=false；private://ket99/p004-p102/normalized-transcripts-v1僅私有locator，不可視為本輪可讀檔案。GitHub有semantic artifact/content units/admission decisions/consumer locator；本輪未全文讀取。Drive .srt搜尋0、main tree .srt 0；原字幕留待定位，不必先重傳99份，先利用有來源引用的衍生資料並標示證據層級。非官方/不可視為官方語言標準。
  - KET Four Skill SRT raw NOT_LOCATED；既有formal projection LOCATED_METADATA：product/a1fs_v1_2_1/u04r360_ket99_four_skill_capability_coverage_projection.py blob 4f59127291192a32f423caa4298b3b18eb3649a7 引用KET99與u04ms02c正式題型投影，檢查四技能各36及不宣稱完整KET；非原字幕清單、非本輪重跑。Drive KET_Data https://drive.google.com/drive/folders/1bASDEjBe24-Z4u2Ijxdpfqqgd1JNSoqc 可查，5子資料夾+3 Compact PDF；23 transport bins及package manifest在根目錄，屬私有KET圖資傳輸包，未解包/hash/授權驗證、不視為字幕。需要補原檔時優先Four Skill字幕和manifest，而不是整批KET圖資。
  - RAZ LOCATED_METADATA：Drive https://drive.google.com/drive/folders/15P1dahD12t9Hsht1cPKIEj8K0oPc6Noz 29直屬項目，Level_A–W 23/23均出現；另derived/bridge/linkage/review及run_summary/run_failed_items；root的manifest.json id 1gNIiNgh8uyohMVhFl1wqJEPJpqrLkYkY及reading source manifest 1reKRq6odwbMr8b98W5wXb5RC54uC5NjS 55452460 bytes可定位，未下載全量。ulga/reports/raz_aw_full_derived_inventory_sync_summary.json blob 1075341a13a7b686515193a589a4dc158ee34195 歷史23級衍生完整性PASS、6級query layer ready/approved、candidate_only、promotion_allowed=false；不是全23級已核准教學。原始PDF/audio/Wordlist分別待定位及授權確認；僅用已核准內容、來源證據與合法衍生素材。RAZ level不直接等同CEFR。
  - AUX 原始親子英文/故事對話/Writing Framework 1–3/獨立RAZ wordlist NOT_LOCATED：E4S舊manifest與 docs/ulga/E4S_P4_S1_DIALOGUE_SOURCE_INVENTORY_READBACK.md blob c85344620992e5e9cb0a5fc3652149a10145fd95 已有候選用途與禁止自動promotion；Drive關鍵字親子英文、Writing Framework、Tire Town返回不相符/其他資料，不能宣稱取得正文或消失。若R01/R02有特定能力缺口再精準找，不把輔助資料搜集變成前置阻斷或新主線。
  - V1 教學衍生資產：PT-R30的Unit01 3805/474/544參照驗證保留，原完整題幹尚待；本輪本地Unit02_Final_Working_Package(1).zip 27 entries含目錄、CRC clean，Q01/Q04/Q05/Q07/Q08/Q09/Q10等名稱可查，不宣稱全量教學驗收。ULGA grammar nodes/edges與runtime graph、sequence、Unit05/06 Reader360及PDF已在main tree定位，不重生、不宣稱完整24單元教材都交付或遷移完成。歷史metadata疑義沿用PT-R30隔離。既有研究引用PT-R27–29仍保留，未全量重審研究全文。
- R00 scoped acceptance：核心3表byte identity 3/3；4個chunk附件parse 4/4且版本差異4/4明示；Drive三目錄metadata、main tree、既有E4S manifest、Cambridge四項、KET99/RAZ歷史report均核對；未定位/未讀正文/版本差異如上；不宣稱全量來源凍結、教育效果、source licensing或runtime PASS。無需使用者現在重新上傳所有資料；優先R01用CEFR 2020官方descriptors及Cambridge YLE/EGP/EVP/NGSL；AUX與SRT缺件在具體需求時精準補。AUD01/02/03/06/07/08/09 PASS scoped；AUD04 NOT_TESTED（未萃取新知識/重審全語料）；AUD05 NOT_TESTED；AUD10以寫入精確回讀為準，同GPT-6.2非獨立第三方。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。
- 核准R00→R05順序：R00 source inventory（COMPLETE_SCOPED）；R01 official capability evidence extraction（下一步，不先規定節點數或章節數；以CEFR Pre-A1/A1描述、YLE Can-do/tasks及EGP/EVP/NGSL來源逐一建立需求，區分接收/產出/互動、語音/拼讀、功能chunks、語法、閱讀與寫作；A1+僅內部細分；不得由模型自創官方標準）；R02 規劃有依賴的能力路徑；R03 與舊24單元覆蓋/差異檢驗；R04 單一情境試教；R05 DeepTutor適用性實測與決策。MAINLINE_DISTANCE=5（新研究剩R01–R05五個階段，非百分比；V1舊線不改）。NEXT_SHORT_STEP=V2-R01_OfficialCapabilityRequirementExtraction；REQUIRED_OPERATOR_ACTION=NONE for R01；Windows原版Probe仍需使用者操作但可延至R05，不另開實作分支、不先大量生成句子。只追加既有會議檔；CI/merge狀態不得預宣稱。

## 36. 追加交握｜PT-R32｜2026-12-08｜V2-R01 Official Capability Requirement Extraction

- 使用者「下一輪」，依PT-R31已核准方案C/R00→R05，做官方能力需求第一層萃取。main d42b359b309bf0560d257c7f6cf118505ce39cf9；PR749 OPEN、head a2d5ceca6c6d21523e3a8df941c92abaca7c9e1c；R00 head English DB CI Readback 48084974628 completed/success（workflow metadata，非教育或runtime實證）。保留既有來源、V1及24單元歷史身分，不建立新權威、不排固定課次、不生教材、不改原有程式、不解鎖A2；A1+是本專案內部鞏固標記，非CEFR獨立級別。
- 重新實讀本地原始xlsx（PT-R31已核對main blob）：EGP Data 1222非空ID列，A1=109且109 unique source ID，15個SuperCategory：ADVERBS16/NOUNS13/DETERMINERS12/MODALITY12/VERBS11/PRONOUNS9/CLAUSES8/CONJUNCTIONS7/PRESENT6/ADJECTIVES5/NEGATION3/FUTURE2/PAST2/PREPOSITIONS2/QUESTIONS1，合計109。原Level字串3列有尾空白（B1 2、A2 1），不影響A1=109，後續strip但保存raw。EGP篩選 Data!A:H、id非空、Level.strip()==A1，沿用原id；109不是109課，也不是每個都必然屬於Pre-A1兒童必要口語產出。EVP total(15696) 15696非空Base Word列，A1=784，645 distinct exact Base Word字串，非645個唯一lemma或sense；POS noun322/verb107/adjective93/phrase59/adverb45/determiner39/preposition37/空30/pronoun23/exclamation18/modal verb6/phrasal verb4/auxiliary verb1，合計784；Topic空306，不以模型猜填權威topic；以source sheet row+Base Word+Guideword+POS+Level定位，不能只用字面合併同詞不同義。EGP/EVP此輪結構與篩選統計全量，逐列語意/必要性/先備/能力映射未完成。NGSL SFI adj：Lemma非空31240列；Wordlist標記1 - NGSL 2809列/2808 distinct exact Lemma，2 - Sup 47、3 - NAWL 955、無標記27429。NGSL頻率排序只供選詞，不是A1級別/兒童習得先備；原表the rank1、be2、and3、of4、to5、a6、in7、have8、it9、you10，依WL_SFI_Rank而非列位置。未確認重複lemma原因/版本，不強制去重原表。官方NGSL 1.2 2809-word list https://www.newgeneralservicelist.com/new-general-service-list ，不聲稱本地表已證實1.2。EGP/EVP證據界線：https://www.cambridge.org/elt/blog/2021/06/23/using-cefr-criterial-features-for-grammar-instruction/ 及 https://www.cambridge.org/core/journals/annual-review-of-applied-linguistics/article/nlpowered-quantitative-verification-of-the-english-grammar-profiles-structurelevel-assignment/8323F1AD466EF982EA47DEFBB0D740D5 （實際檢索題名 NLP-powered quantitative verification...，正確可查URL https://www.cambridge.org/core/journals/annual-review-of-applied-linguistics/article/nlppowered-quantitative-verification-of-the-english-grammar-profiles-structurelevel-assignment/8323F1AD466EF982EA47DEFBB0D740D5 ）。EGP主要learner writing corpus證據，不等於兒童口語先備或教學順序。
- PRIMARY STANDARD：Council of Europe CEFR Companion Volume 2020 https://rm.coe.int/cefr-companion-volume-with-new-descriptors-2020/16809ea0d4 ，本輪以帶#page=86可讀入口開全文並回讀7個overall scales及選定competence scales；下列是中文意譯的需求摘要，不是原文複製、新官方ID或全量descriptor ledger。原PDF printed pages p48/p54/p62/p66/p72/p92/p132/p134/p136已圖文抽查；p83及p135 screenshot回傳Internal Error，使用已取全文相應表格文字/官方phonological competence頁 https://www.coe.int/en/web/common-european-framework-reference-languages/cefr/phonological-competence （實際官方URL https://www.coe.int/en/web/common-european-framework-reference-languages/phonological-competence ），不冒稱兩頁圖像成功。p48 overall oral comprehension：Pre-A1熟悉情境詞/數字/日期等，極簡問答陳述需慢清楚/圖示手勢/必要重複；A1慢清楚語言、留停頓、熟悉主題具體資訊。p54 overall reading comprehension：Pre-A1圖片支援熟悉詞辨識；A1逐短語理解極短簡單文本、可重讀。p62 overall oral production：Pre-A1短語個人基本資料；A1簡單多為獨立短語描述人地。p66 overall written production：Pre-A1基本個人資訊可字典支援；A1簡單詞/表達及獨立短句傳達個人相關資訊。p72 overall oral interaction：Pre-A1個人/日常簡短套語問答手勢支援；A1熟悉或立即需求的簡單主動/回應，需慢速重述修補。overall written interaction（p83表格文字）：Pre-A1以短語填表/留言可字典支援；A1詢問/提供個人資料。p92 overall mediation：Pre-A1此總表no descriptors available（不是全部mediation子表無）；A1表示興趣、轉達短標示公告的可預測簡單資訊。p132 grammatical accuracy：Pre-A1短陳述基礎語序；A1有限熟悉結構與句型控制，非零錯誤。p135 phonological control：熟悉詞可懂、對話者支援、發音/重音語調影響理解分開評量；非母語口音懲罰。p136 orthographic control：Pre-A1此量表無描述；A1抄熟悉詞/短語、個人資料拼字、基本標點。General linguistic range官方descriptor search https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search ：Pre-A1單詞/基本表達，A1基本單分句允許省略。保留支援條件與實際學習證據的分別；不把支援條件偷換成無提示、母語速度或全句必答。尚未逐項抽取全部CEFR細分scale（線上互動、社會語言、語用、策略、子級mediation等須後續按用途review，不得默認全覆蓋）。
- CHILD TASK EVIDENCE：Cambridge 2023 YLE Can Do poster https://www.cambridgeenglish.org/Images/461492-young-learners-can-do-statements-.pdf p1已實讀圖文。Pre A1 Starters 10項摘要：理解簡句/答簡問/極短故事/簡指令/日常物件描述/字母辨寫/姓名簡詞拼字/熟人熟物命名/極短對話/抄詞短語短句。A1 Movers 10項摘要：同意不同意/互問近況喜好/描述物件圖像動作/校園問答/理解簡單書面句/寫個人資料短句/圖輔助故事理解/寫喜好短句/讀簡單標示公告/圖輔助簡短故事講述。此為20個海報項目，不宣稱完整YLE handbook Can-do或全部CEFR。紙筆exam formats https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/format/ 和 https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/format/ 實讀全部28 parts（Starters L4/RW5/S4=13，Movers L5/RW6/S4=15）。Pre-A1 task shapes：L姓名描述/數字拼字/細節選圖/聽色彩位置操作；RW圖句真假/圖文yes-no/字母重排拼字/名詞填文/圖故事單詞答；S指物放卡/圖物描述問答/物卡問答/個人問答。A1 task shapes：L姓名描述/表格詞數/配對細節/對話選圖/聽指示上色寫詞；RW定義配對/對話回應/文意填詞與主旨/事實文法填空/故事補句/圖像自主句；S圖差異/故事續述/異類辨析理由/個人問答。以上為觀察行為依據，非強制以考試題型作每日教材。Movers動作描述與故事例可能含現在進行/過去等；不能因V1 Unit順序或EGP單一來源級別就禁止所有早期套語接觸，也不能把該例自動解鎖完整文法。CEFR與Cambridge的要求粒度、支援情況與來源分開標記，衝突留R02/R03查核。
- CANDIDATE REQUIREMENT MATRIX（研究需求群，不是模組/課次/正式KP ID；來源→可觀察任務→必要記錄）：
  1 聲音理解/詞義辨識：CEFR p48 + Starters L1/3/4；依真實音訊指認詞/動作/顏色/位置，控制圖片猜測及重播，分辨純視覺/音訊結果。
  2 具體資訊提取/指令：p48/p72 + Starters L2/S1、Movers L2/3/5；依語音完成指認/操作/填資訊，記錄重播/提示與操作結果。
  3 口語提取/描述：p62 + Starters S2/3、Movers S1/2；熟悉個人、物件、場所、動作到圖差異/故事，觀察自主詞句、相關性、可懂度；單詞合理時不可當全句缺陷，但句型產出目標另測。
  4 口語互動：p72 + Starters S4、Movers S4及poster；回應、主動問、確認/修補；記首答、對話者支援、是否成功傳達，不把AI示範後跟念當獨立能力。
  5 文字辨識/閱讀理解：p54 + Starters RW1/2/4/5、Movers RW1–5；詞/短語到極短文本、圖輔助故事、文意與細節，控制看圖猜測；分開朗讀準確/理解。
  6 書寫/書面互動：p66、written interaction、p136 + Starters RW3/4/5、Movers RW6；拼寫、抄寫、填空、自主句、簡短個人訊息，記錄產出/支援/內容/標點。
  7 語言形式與功能：p132/general range + EGP109及EVP784；同一詞義/結構辨識、受控變化、情境產出分開；例如EGP 1741163708789x105964971324936210（冠詞+名詞）、1741163708789x344483096716751800（a/an+adj）、1741163708789x174288205596050180（a+very+adj）、1741163709005x427091401714639400（所有格限定詞）；EVP can的REQUEST/OFFER/ABILITY/POSSIBILITY均A1不同guideword，have的POSSESS/EAT-DRINK/BE ILL亦不同，不以字面學過就全義掌握。NGSL只提供頻率加權；Chunks用原EVP source及版本決議。此為例示映射，未批准逐ID先備。
  8 語音可懂度及文字基礎：CEFR phonology/orthography + poster；發音/韻律/字母/音素-字母對應/解碼/編碼分開；補教學證據IES WWC 2016 K–3 https://ies.ed.gov/ncee/wwc/PracticeGuide/21 （一般初等識讀，非CEFR/台灣EFL直接等同）；2017 primary EFL research synthesis https://doi.org/10.3389/feduc.2017.00015 、2021 L2 PA/phonics meta-analysis https://doi.org/10.1177/21582440211059168 （檢索摘要支持解碼/音韻意識，不宣稱整體閱讀理解/口語同步改善、未全文質量重評）。候選觀察陌生規則詞解碼、聽音辨識、拼寫及原聲可懂度；不憑ASR轉寫就判發音。
  9 基本資訊轉達/合作：p92 overall mediation + child classroom adaptation，傳達簡易標示資訊/表現對同伴意思的理解；Pre-A1 overall no descriptor不能創造必過門檻；是否納入兒童核心路徑由R02確定。其他語用/禮貌/策略保留review不算已映射。
- R01 scoped結果：3原始表重新解析；EGP109/EVP784/NGSL2809來源列篩選完成；7 CEFR overall scales+選定語言能力表、YLE海報20項、紙筆28 parts完成第一層需求抽取；9個研究需求群是本輪分析決定，非新增九單元或標準化ID；尚未逐列語意映射、完整CEFR子量表/YLE handbook版年及詞表比對、各候選依賴/掌握閾值與教學試驗。A1+內部分層應以已核准A1的獨立性/多情境/流暢度/延後證據作候選設計，不以全部更高級特徵當預設課綱；R03須對原24單元及遺漏知識完整保留/延後/排除有理由，不強行保留課數。本輪未取得SRT原文或大規模新資料，不改原資料。AUD01/02/03/06/07/08/09 PASS scoped；AUD04 PARTIAL（源資料結構與示例、完整語意/先備未驗）；AUD05 NOT_TESTED；AUD10依原會議精確回讀。GPT-6.2角色非獨立稽核。V1 KEEP，V2_EFFECTIVE=false，A2 LOCKED，DEEPTUTOR_RUNTIME=0/6。
- NEXT_SHORT_STEP=V2-R02_CapabilityLearningPathDesign（基於R01需求群建立第一版候選依賴與可測條件，從一個初學情境反查需求、逐來源細化，不先大量製作教材；欠缺逐ID/子量表核驗隨需求映射進R02，R03不得以R01第一層摘要宣稱全覆蓋）。MAINLINE_DISTANCE=4（R02–R05研究階段，非教學完成率）；REQUIRED_OPERATOR_ACTION=NONE for R02。只追加既有meeting，不新增source authority，不修改main，CI/merge以實查為準。

## 37. 追加交握｜PT-R33｜2026-12-08｜V2-R02 Capability Learning Path Design

- 使用者「核准, 下一輪」延續PT-R32；本輪R02僅做能力依賴候選、局部原始來源對照及可觀察驗收契約。現讀main d42b359b309bf0560d257c7f6cf118505ce39cf9；PR749 OPEN、head 625bb5ae4be4c9a2362b755f466e7d6ddbb333a5；R01 head English DB CI Readback 48086844123 completed/success（metadata，非教學/引擎實測）。實讀 sequence.json blob e13c70b4d14476cde900e91861db38aa8ba3ce03（24單元）、runtime/graph.json blob 6650c5de93e53850e4b32fe845b652c4d9af311a（73 nodes/152 edges/24 coverage）、ulga/grammar/grammar_edges.json blob 2bdcfce507a9d48d459b3ba2008e46d45d53ddd7（66 edges）。保留舊圖及ID，不移除V1 gate。原GEDGE_000006 articles REQUIRES This_is、000008 plural REQUIRES articles、000011 place preposition REQUIRES be、000005 can PRECEDES present continuous，不能不加區分直接當V2普遍必修先備；R03逐項比對決議，非本輪修改。
- 研究基礎（本輪重新查公開網頁/摘要，未宣稱全文重評）：CEFR action-oriented/social-agent https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-in-the-classroom 、https://www.coe.int/en/web/common-european-framework-reference-languages/the-user/learners-as-a-social-agent （接收/產出/互動/轉達）；Cambridge https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/format/ 及 https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/format/ （任務證據非固定教學順序）；Nation 2007 https://doi.org/10.2167/illt039.0 四軌平衡；Loewen & Sato 2018 https://doi.org/10.1017/S0261444818000125 互動與回饋；Hoover & Gough 1990 https://doi.org/10.1007/BF00401799 分開字詞辨識與語言理解，非單一排序或完整閱讀模型；IES WWC https://ies.ed.gov/ncee/wwc/PracticeGuide/21 音韻/音形/解碼/文本，K–3閱讀證據非台灣EFL直接實證；Van de Pol 2010 https://doi.org/10.1007/s10648-010-9127-6 支援應變/撤除/責任轉移；Kim & Webb 2022 https://doi.org/10.1111/lang.12479 間隔練習支持延後保留，不定固定日數。PT-R32 CEFR printed page/YLE引用沿用，未本輪重開PDF；細分量表與完整詞表尚需稽核。下列是候選工程操作分解，不是研究證明全部edge或官方課綱。
- 依賴方向 prerequisite→target。REQUIRES_COMPONENT=限定任務確實需要的特定操作/詞義/音形條件，只控制獨立驗收的可判定性，不禁止教學接觸、共同訓練或直接診斷取證，絕非整個前置節點/章節100%通過。多入邊依任務型別判斷，未適用不阻擋；M1 oral/written二路按來源選擇。SUPPORTS=互相支援不鎖；SCAFFOLD=允許先使用固定chunk，不代表內部語法獨立掌握。初次接觸/有提示訓練/診斷/正式驗收分開；已直接觀察到構件能力可認定本次所需構件，不強制先測整節點。禁止未知條件變PASS。詞彙、文法、聲音、文字的接收與產出不合併單一掌握標記。所有節點為研究局部標籤，非新canonical ID、課次或固定單元數；正式課綱未核准。
- 候選能力圖（PT-R32九群號碼，CEFR頁碼沿用，EGP Data row為xlsx實際1-based row，EVP row同理）：

| 研究節點 | 能力 | R01需求群 | 來源 | 可觀察任務 |
|---|---|---|---|---|
| O1 | 語音詞義辨識 | 1 | CEFR p48; Starters L1/3/4 | 聽詞指物；無文字線索 |
| O2 | 聽指令與具體資訊 | 2 | CEFR p48/72; Starters L2/S1; Movers L2/3/5 | 依音訊執行或提取資訊 |
| O3 | 口語詞義提取 | 3,7 | CEFR p62; Starters S2/3; EVP | 依物件/意義自主命名 |
| O4 | 固定功能語塊 | 3,4,7 | CEFR p62/72; EVP; PT-R29 | 不給答案時使用熟悉表達 |
| O5 | 片語組合 | 7 | EGP Data 311,313,346,750,751 | 在未示範組合中選擇限定詞/修飾/數量 |
| O6 | 基本子句組合 | 3,7 | EGP Data 179,181,183,1030,1186,1188,1216 | 新詞與主詞下形成符合目標的句子 |
| O7 | 問句及語義回應 | 4,7 | EGP Data 206,489,496,1133; CEFR p72 | 依資訊缺口自主問/答；套語另記 |
| O8 | 指涉與語境追蹤 | 5,7 | EVP the PARTICULAR/it THING; EGP Data 1030; PT-R30 | 在兩個以上候選物中追蹤同一指涉 |
| O9 | 連續語言理解 | 1,2,5 | CEFR p48/54; Starters RW5; Movers L3/4 | 極短故事的事件/細節理解 |
| O10 | 連續描述與敘事 | 3,7 | CEFR p62; Movers S1/2; EGP Data 173,241,285,286,889 | 描述圖差異、依序講述事件 |
| O11 | 雙向口語互動 | 4 | CEFR p72; Starters S4; Movers S4 | 回應、主動詢問、澄清；可用短答 |
| L1 | 音韻與音素辨識 | 8 | IES WWC PracticeGuide21; PT-R32 | 聽音分割/合成，不看文字 |
| L2 | 字母與音形對應 | 8 | IES WWC PracticeGuide21; Starters RW3 | 辨認已教字母音，無全表先修 |
| L3 | 字詞辨識與解碼 | 5,8 | IES WWC PracticeGuide21; CEFR p54 | 讀熟詞及未練習的規則詞，分開計分 |
| L4 | 編碼與拼寫 | 6,8 | IES WWC PracticeGuide21; CEFR p136; Starters RW3 | 聽音拼字，常見不規則詞另測 |
| L5 | 文字意義與篇章閱讀 | 5 | CEFR p54; Movers RW1–5; Hoover & Gough 1990 | 無朗讀提示讀短文答意義 |
| L6 | 書面產出 | 6,7 | CEFR p66/p136; Movers RW6 | 自行寫個人相關短句，拼寫及內容分開 |
| L7 | 書面互動 | 6 | CEFR written interaction p83 | 填表、讀/寫簡短留言回應 |
| M1 | 簡單資訊轉達 | 9 | CEFR p92; PT-R32 | 將簡單標示或語音訊息傳達給對方 |
| P1 | 語音可懂度 | 8 | CEFR p135; Loewen & Sato 2018 | 真人或已驗證語音評量，記支援及可懂度 |

- 邊表（操作限制，非整節點解鎖規則）：

| 來源 | 目標 | 類型 | 適用條件 |
|---|---|---|---|
| O1 | O2 | REQUIRES_COMPONENT | 目標聽指令的關鍵語音詞義；已知指令整塊理解亦可直接證明 |
| O1 | O9 | REQUIRES_COMPONENT | 僅限獨立聽懂該段關鍵詞/表達，不要求全部詞彙 |
| O3 | O5 | REQUIRES_COMPONENT | 口語組合所需的指定詞義可提取；書面組合另用文字路徑 |
| O3 | O6 | REQUIRES_COMPONENT | 目標口語子句中的必要詞義/動詞可提取 |
| O5 | O6 | REQUIRES_COMPONENT | 僅當自主子句需要該名詞片語結構 |
| O6 | O7 | REQUIRES_COMPONENT | 僅限對應句型的自主問句轉換；熟悉問答chunk不受此限制 |
| O6 | O10 | REQUIRES_COMPONENT | 自主多句敘述需目標簡單子句，單詞/套語敘述可先行 |
| O8 | O10 | REQUIRES_COMPONENT | 只在目標敘事需跨句同一指涉時 |
| L1 | L3 | REQUIRES_COMPONENT | 陌生規則詞獨立拼讀的目標音素合成 |
| L2 | L3 | REQUIRES_COMPONENT | 陌生規則詞所涉及的音形對應；熟詞辨識可另有直接證據 |
| L1 | L4 | REQUIRES_COMPONENT | 目標規則詞的音素分割 |
| L2 | L4 | REQUIRES_COMPONENT | 目標規則詞的音形對應 |
| L3 | L5 | REQUIRES_COMPONENT | 獨立閱讀需識別目標文本關鍵詞；接受直接字詞辨識證據，不必全部phonics |
| L4 | L6 | REQUIRES_COMPONENT | 僅限獨立拼寫評量所需字詞，非寫作想法/口述前置 |
| L5 | L7 | REQUIRES_COMPONENT | 需要閱讀對方書面訊息時 |
| L6 | L7 | REQUIRES_COMPONENT | 需要自行寫出指定訊息時 |
| O9 | M1 | REQUIRES_COMPONENT | 口頭訊息轉達需要理解該訊息；非所有故事理解 |
| L5 | M1 | REQUIRES_COMPONENT | 書面標示轉達需要讀懂該標示；與O9依任務模式擇一非AND |
| O1 | O3 | SUPPORTS | 聽覺輸入與提取相互促進；允許從文字/情境直接取證 |
| O4 | O5 | SUPPORTS | 語塊分析及替換，可先學詞後組合 |
| O4 | O11 | SCAFFOLD | 熟悉問候、請求、回應，可先互動不解鎖全部文法 |
| O2 | O11 | SUPPORTS | 聽懂對方意圖支持互動 |
| O7 | O11 | SUPPORTS | 主動問答支持互動，非先完成所有問句 |
| O9 | L5 | SUPPORTS | 語言理解支持閱讀；無強制先完成口語故事 |
| O6 | L6 | SUPPORTS | 句型組織可跨模態支援，不要求先口語達標 |
| P1 | O11 | SUPPORTS | 可懂度支持互動，不以母語口音設門檻 |
| O8 | L5 | SUPPORTS | 指涉追蹤支持短文理解 |

- 本輪用JS對上述同一資料陣列實跑結構檢查：{"nodes":20,"edges":27,"requires_component":18,"supports":8,"scaffold":1}；{"unique_nodes":true,"unique_edges":true,"valid_endpoints":true,"no_self_edges":true,"required_component_dag":true,"all_9_requirement_groups":true,"all_nodes_have_source_and_test":true,"all_edges_have_scope":true}；required-component Kahn topological traversal 20/20，僅無環證明，順序不是正式教學進度；無learner/runtime/DeepTutor/CI新head測試。20個節點覆蓋9個研究需求群的標籤，不是全CEFR descriptor覆蓋，也不是新20課。
- 局部原始資料逐列回讀（本輪openpyxl實際讀附件EGP Data及EVP total(15696)，非僅R01摘要）：EGP Data 311=1741163708789x105964971324936210 article+noun；313=1741163708789x344483096716751800 a/an+adj；312=1741163708789x174288205596050180 a+very+adj；346=1741163709005x427091401714639400 possessive determiners；750=1741163711539x336320676887564860 det+adj+noun；751=1741163711539x384428957229715900 det+noun；787=1741163711821x759916598484829700 plural -s；1030=1741163713868x463659211645272000 subject pronouns；1186=1741163715288x539616242661052000 linking be；1216=1741163715608x123988758899529200 be+complements；179=1741163708329x286701804737242940 simple affirmative clause；206=1741163708336x928067678664856700 be interrogative；489=1741163710388x273734335473510240 can question；496=1741163710391x459074403345042000 can requests；938=1741163713112x603850914179882600 prep+NP；953/956 present continuous affirmative/use in progress；887/889 past simple affirmative/everyday events；436/437 will affirmative/plans。EVP source rows 233 book FOR READING/639 bag/6630 pen/6631 pencil/7741 red COLOUR/10978 in INSIDE/11050 on SURFACE/11020 I/11064 my/11097 it THING/10862 a NOT PARTICULAR/11177 the PARTICULAR/10827 can REQUEST/3817 help DO PART OF WORK/11119 please POLITE REQUEST/10786 where/11294 what QUESTION/4289 have POSSESS/5352 like ENJOY/10968 hello GREETING/11164 thank you GRATEFUL；均A1。原EGP row329 'this' WITH SINGULAR NOUNS只支援this bag，不直接證明This is的代名詞用途；疑義不冒填。選定詞義可作pilot候選而非要求學完784列。第一階段候選不移除will/past/continuous等A1來源；R03查舊單元/原EGP逐ID/EVP sense與YLE差異，不以舊Unit先後排除。
- 候選微型情境（My school bag，研究示例，非正式新教材、非R04實際試教）：初始book/bag/pen/pencil/red（上述EVP來源，數量只是例子）；O1聽辨物件；O3無文字命名；O4用“This is my bag.”熟悉套語，不能以此證明自由be agreement或全部所有格；O5 a pen→a red pen→my red pen，兩類限定詞替換、不能a my red pen；O2聽“Put the pen in the bag.”並操作，命令式不是本輪已映射EGP產出節點，不要求自主造imperative；O6“I have a red pen.” / “The pen is in my bag.” 分別測目標詞義與子句；O8 先提 a pen 再 the pen/it，圖片需有足夠指涉證據；O7/O11 “Where is the pen?” / “In my bag.”（溝通有效）與“It is in my bag.”（句型目標獨立評分），可先學問句chunk，不能以此證明全部WH/BE inversion；“Can you help me, please?” 可先作功能chunk，再以未示範的動詞/對象測can request構造，不混can ability。L1/L2/L3/L4從pen/bag/red涉及已教的音形開始，pencil/book並非同一CVC解碼目標，先不強迫以同規則解碼。L5讀短文本找指涉與位置，避免圖片單獨透露答案；L6/L7寫簡短訊息，若已給全文範例只算模仿；M1依訊息轉達。更換玩具箱/不同物品與位置為transfer候選，不能宣稱已做實驗。
- 學習證據契約候選：不採總分單線。每次目標skill/sense/operation、source_ref、task_id、modality、response、meaning/task_success、target_form_result、pronunciation_observability、assistance_level（NONE/CONTEXT/PROMPT/MODEL/ANSWER，支援規格/CEFR允許的自然對話支援與答案提示分開記）、attempt_type（practice/assessment/transfer/delayed）、timestamp、prior exposure/context、error tags及void reason。文字回答不能替代真實音訊/口語可懂度。M1識別/M2受控/M3獨立/M4遷移只是候選能力證據型，非CEFR正式分級，M5延後保留為獨立時間軸，不是必然最後一步。某目標有獨立答對不代表同詞所有義或同結構所有變體；模型示範後答對不算獨立；溝通正確而目標形式錯分開記；陌生情境需控制未教詞彙，否則回查詞義與聲音；拼讀正確但不懂意思走L5語言理解補救，而非重教全部音形；能說不能讀走L1–L3按缺口；會填空但不能自主表達走O5/O6 prompt fading。練習順序由當下缺口和目標任務決定，不固定關卡通過率/題數/日期或直接採用DeepTutor mastery公式。四軌應貫穿課程，不設每次硬25%。
- R02 scoped design complete；20個節點與27邊為本輪選定第一版候選而非固定數目/已正式核准；8項結構檢查PASS，原始相關行實讀，不能作完整教學驗收。既有source/authority未變，未生成大量題庫，不新建平行資料庫，未修改main；SRT原文、Chunks版本、全109/784逐列映射與細分CEFR、YLE完整覆蓋仍未完成。AUD01/02/03/06/07/08/09 PASS scoped；AUD04 PARTIAL（選定source示例與依賴結構，未全量語意/自然度/教學驗證）；AUD05 NOT_TESTED；AUD10依精確回讀。開發/紀錄/稽核均GPT-6.2非獨立第三方。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。
- MAINLINE_DISTANCE=3（R03–R05研究階段，非教學完成率）。NEXT_SHORT_STEP=V2-R03_V1CoverageReconciliation（先使用原24個canonical unit IDs與EGP 109 source ID做逐項能力投影，含未映射/可重用/需拆分/延後/缺口/證據不明；EVP 784按詞義及需要程度查漏，CEFR/YLE未覆蓋列顯示未驗而非任意排除；檢查現在進行式等官方需求與舊24清單差異，避免因圖譜改造遺漏知識。只做映射稽核，不自動改教材或重生成）；REQUIRED_OPERATOR_ACTION=NONE；原版Windows probe仍待，非R03阻斷；CI/merge以實際查核為準。

## 38. 追加交握｜PT-R34｜2026-12-08｜V2-R03 V1 Coverage Reconciliation

- 使用者「核准, 下一輪」延續PT-R33，R03範圍僅原24單元、109 EGP來源ID及784 EVP來源列之覆蓋稽核/候選能力投影，選取R04可重用樣本。不改原canonical、V1教材/程式、runtime、學習紀錄或A2 gate，不大量生題，不新增平行authority。現讀main d42b359b309bf0560d257c7f6cf118505ce39cf9，PR749 OPEN、head e0b1882b7dec6b5519ac17ab3aec5b14daf64478；R02 head English DB CI Readback 48088817156 completed/success（metadata，非教育實證）。本輪以原始附件xlsx實讀OOXML/JSON為準，EGP SHA256 2d3f59db3192e322fc2308cae780ac389e1cf72f95c4cbdeaa087598a08bef36、EVP 5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15；與PT-R31一致。EGP Data D.strip()==A1共109唯一ID，逐列讀Can-do/Guideword；EVP total(15696) C.strip()==A1共784唯一row locator、645 exact Base Word，逐列讀原始欄位，不假設每列有完整定義。
- 舊權威復用：ulga/graph/a1_egp_canonical_mappings.json blob 16d628b3fdaf89492f448ecded73527204eb2794 ACTIVE canonical overlay（非destructive merge）；ulga/mappings/a1_verified_mapping_import_batch_01.json blob 2192db4998450c5ec7e786a21dbf556c938ef585、batch_02 blob ccf341637f1cf5db695c97ff000cb3d8463a7e17、batch_03 blob 10885415dee305cb9c2062f25595ead3aae1a52c，實讀全部mapping_import_units的egp_row_ids/new_unique_egp_row_ids並以原始109 IDs做集合差，118 reference occurrences=58+33+27、109 unique、9重複引用、missing=0、extra=0；不是重新創造109 IDs。24個unit sequence blob e13c70b4d14476cde900e91861db38aa8ba3ce03，23個單元在三批有直接計數引用、Unit07為batch03明示deferred non-coverage mapping reference only（3條引用，其來源已透過其他單元被計數，不可解釋成完全無來源或無教材）；candidate_buckets blob 6b2d98a26ffd701d9e8ea7516210c9572b9d2027 U07 rows327,328,329；grammar_nodes blob 589361e71c23d711a21fa0502fb86b22b21c0753 U07既有證據另含A2等級待核，不重標；歷史full teachable coverage report blob 2c375251aa0e5c0cdead27d1eff3f04c8da1a083記載24/24 candidate teaching/practice/assessment、109/109 source rows、144 practice/48 assessment、0 promoted private units、0 mastery-trackable（歷史候選report，不推論目前V1已發行的全部教材也為0）。本輪不重跑V1 runtime/validator，不宣稱24單元全部實際教學已驗。
- 逐單元來源列對照（數字是EGP Data原始1-based row，允許原始重疊；完整canonical unit ID沿用sequence，以U01–24為短標籤；研究建議非立即修復）：
  U01 Articles 10: 311,312,313,314,315,318,327,328,357,359 → O5/O8/O4，按冠詞/時間PP/固定語塊/指示/量詞拆分；實讀已批准Unit01 contract，核心311/313、引導312、其餘7明示deferred_not_assessed；不能當10項已教。
  U02 Regular plural 4: 749,750,751,787 → O5，複數-s與NP構造分開。
  U03 Subject pronouns 8: 1023,1024,1025,1027,1028,1029,1030,1086 → O6/O7/O8，區分主/受格、問句、it身份及不定代詞。
  U04 Place PP 3: 801,938,940 → O2/O5/O6；實讀Q01 contract blob 66b79dc1788dd5e473d28c116782e4122e243f6a 的KP023/024/025限定PLACE_SPATIAL_RELATIONS_ONLY，非時間/抽象/受事等；新圖保持place範圍，其他語義須另核證。
  U05 BE 6: 48,719,804,1182,1186,1216 → O6，copula/negation/auxiliary be分開，1182對應progress。
  U06 Can statement 12: 488,489,490,491,493,496,497,657,661,670,671,672 → O6/O7/O11，can form/function及will/would分開。
  U07 Demonstratives 0直接計數（候選327,328,329，deferred refs 3，不計增量）→ O5/O8，指示詞/時間表達，this/that/these/those廣度待核。
  U08 Object pronouns 9: 1023,1024,1025,1027,1028,1029,1030,1084,1169 → O6/O7/O8，subject/question/object/indefinite及prepositional verb分開。
  U09 Possessive determiners 3: 327,329,346 → O5/O8，346才是possessive determiners，327/329屬this；保留來源、不以三條等同所有格三個技能。
  U10 Present simple basic statements 6: 953,956,970,971,972,1188 → O6，953/956實為present continuous，970/971 habit/affirmative、972 intensifier、1188 lexical main verbs。
  U11 Adjective phrases 4: 3,35,44,52 → O5/O4，52限my best friend，不開放所有superlative。
  U12 Adverb phrases 16: 81,82,84,86,87,112,117,118,121,124,127,128,130,131,136,143 → O4/O5/O6，按位置/時間/程度/頻率/固定表達重分流。
  U13 BE interrogatives 1: 206 → O7，保留form，情境另映射。
  U14 Can negative 1: 724 → O6，和U06相關但不重計來源。
  U15 Coordination 8: 172,173,285,286,287,288,289,291 → O5/O10，詞/片語/句子/子句、列舉、轉折分開。
  U16 Declarative clauses 4: 179,181,182,183 → O6，肯定/BE否定/lexical否定/modal肯定保留。
  U17 Past simple 2: 887,889 → O6/O10，regular/irregular及everyday events；不因第一情境不使用而刪除。
  U18 Present simple negatives 2: 718,969 → O6，保留don’t與否定型。
  U19 There is 2: 1212,1214 → O6，there is/are單複數保留。
  U20 Verb complement 4: 1184,1192,1196,1197 → O6/O4，modal types與to/-ing pattern分開。
  U21 Will future 2: 436,437 → O6，form/plan；另U06 657/661不可遺漏。
  U22 Because 2: 241,304 → O10，reason/從屬連詞，不能以詞because出現就證明自主組句。
  U23 Noun phrases 7: 752,777,778,781,798,802,803 → O3/O5/O6/L4，noun compound/proper/common及句法角色/時間adjunct分開。
  U24 Present simple yes/no 2: 1027,1133 → O7；1133明確modal yes/no，1027含aux/modal；不能以此兩項證明do/does問句覆蓋，另依YLE/語言證據查。以上24/24查核為mapping scope，不是實際教材逐題/全部現行課程審核。
- 明確差異：原EGP 953/956的present continuous已是A1（row1182 auxiliary be），舊GRAMMAR_PRESENT_CONTINUOUS_BASIC introduced_stage=A2且不在24 sequence，卻由U10/U05收錄這3來源；這是scope/label gap，不宣稱所有V1實際教材沒有現在進行式，V2保留這3個來源操作並在未來情境核驗，A2仍LOCKED。U06涵蓋will/would與can questions/negative，不能作can statement單一掌握指標。U24 modal questions及U03/U08的subject/object交叉引用不是互相獨立教學證據；U01核准contract blob 32ba2b6f9405783a5ed21354cec1991f551a7948 及approval blob 6ecd658ae654517523a2d7f99285224f1ac1ad5b明確2 core/1 guided/7 deferred；不將舊deferred自動升級。Batch03副詞split名稱與原EGP明確不一致：TIME bucket rows81,82,84,86,87含here/there、程度、頻率；PLACE bucket rows112,117,118含very+adj/time；FREQUENCY rows121,124,127,128含程度/時間/前置/頻率；DEGREE_AND_MANNER rows130,131,136,143含時間/地點/程度。NOUN splits亦混合功能（COMMON_PROPER rows752/777/778、NOUN_PREMODIFIER rows781/798）。這是可重現分類疑義，不是證明所有已核准句子錯誤，現階段不修V1、不開修復支線。原R02 20 nodes是粗粒度，須保留各操作/語義並避免單一O6 mastery覆蓋所有52個主投影來源。
- V2候選逐列路由（非canonical、非課程數量；19個分析family主路由互斥，cross-links依任務定義；保留原source ID/row不做合併；每群row列表可直接反查）：
  NP_ADJECTIVE_QUANTITY O5 (17): 3,35,44,86,112,127,311,312,313,346,357,359,749,750,751,752,787
  FIXED_EXPRESSIONS O4 (3): 52,81,315
  ADVERB_PLACE O6 (3): 82,118,136
  ADVERB_TIME O6 (4): 117,124,131,143（124一般前置、143時間/程度，family僅主路由不抹除多義）
  ADVERB_DEGREE_FREQUENCY O6 (6): 84,87,121,128,130,972（121兼時間；頻率/程度需細分）
  REFERENCE_DETERMINER O8 (6): 318,327,328,329,1024,1029（generic/指示/時間/指涉，1029非直接受格）
  TIME_AND_OTHER_PP O5 (4): 314,801,938,940（非把PP限於時間）
  CLAUSE_AND_NEGATION O6 (21): 48,179,181,182,183,718,719,798,802,803,804,969,1025,1028,1030,1084,1086,1169,1186,1188,1216
  QUESTIONS O7 (5): 206,489,1023,1027,1133
  COORDINATION_REASON O10 (10): 172,173,241,285,286,287,288,289,291,304（詞/片語也需O5/O6，不等同跨句）
  MODAL_FORMS O6 (4): 488,490,724,1184
  MODAL_FUNCTIONS O11 (7): 491,493,496,497,670,671,672（ability/possibility亦可O6/O3；非必須對話）
  FUTURE_PLANS O6 (4): 436,437,657,661
  NOUN_LEXICAL_CLASSES O3 (3): 777,778,781
  PAST_AND_EVENTS O10 (2): 887,889
  PRESENT_PROGRESS O6 (3): 953,956,1182
  PRESENT_HABIT O6 (2): 970,971
  COMPLEMENT_PATTERN O6 (3): 1192,1196,1197
  EXISTENCE O6 (2): 1212,1214
  機械檢查所有109原row恰好一次主family、無missing/extra，保留118舊ref，primary routing O5 21/O6 52/O4 3/O10 12/O7 5/O8 6/O11 7/O3 3；能力節點可有其他來源，不以無EGP主路由推論phonics/listening不存在。這些family是人工依原Can-do所做本輪候選分流，尚非已驗證的獨立掌握粒度；不凍結19個分組，不新增19單元。
- EVP全784 source rows做row-wise source POS routing（不冒稱完整詞義/教學順序/必要性逐項審定）。8 lanes: noun+adjective lexical content415、verb+phrasal verb action/state111、phrase+exclamation chunk candidate77、adverb modifier45、determiner+pronoun reference/quantity62、preposition relation37、modal+auxiliary7、原POS空30 review；合計784。保留原row/guideword/POS/topic，329空guideword、306空topic（缺欄不一定內容錯）、10列有相同word/guideword/POS（5 pairs: as well 11503/15613, for example 11952/12697, of course 12118/13581, very much 13607/15400, would like sth/to do sth 13665/15389），其中6列A:F全同（for example/of course/very much各2）但仍保留來源row，不擅自merge。30原POS空含clothes、conjunction/numbers等，歷史vocabulary_authority_qa_audit.json blob c1841dcf8f3a885e561c9bdf456f8af89acbd6ce 指15696 mounted、784 A1、sense ID preserved、全庫missing POS=1，為歷史衍生庫，與原表30 A1空欄不矛盾；本輪未重讀全部衍生node的補值來源，不宣稱一一canonical EVP ID映射已驗。22 rows為R02情境相關來源重讀樣本（233,639,6630,6631,7741,10978,11050,11020,11064,11097,10862,10875,11177,10827,3817,11119,10786,11294,4289,5352,10968,11164），不是已正式admitted；其餘762優先級UNDECIDED，不強制全784作每個孩子的active production。can REQUEST 10827/OFFER10828/ABILITY10858/POSSIBILITY10879，have BE ILL3589/EAT-DRINK3683/POSSESS4289，in INSIDE10978/DURING11006，on SURFACE11050/CONNECTED11051/DAY-DATE11091，需分sense/function；完整詞義、YLE詞表對照、Pre-A1需求、NGSL priority與個別需要未全審；不因原POS空而排除。不重建chunks authority，版本問題維持待核。
- R04重用候選：實讀既有Unit01 3805 profile JSON（PT-R30來源SHA a4c33d7c2a460ad5a81397d7ab184b682bc456359fae7c286d168c352258835d）選9條原ADMITTED exact sentence IDs，未改原文/metadata：U01-SENT-03EED5589DC38906 I can see a bag.; U01-SENT-07F90D25F8B71937 I can see an apple.; U01-SENT-10A62FAB4B579AA8 This is a book.; U01-SENT-1148DC1ECCFD9A6F I can see a book.; U01-SENT-173EA86597EACE79 This is a small bag.; U01-SENT-1C29ABFD5F33C42D The book is in the bag.; U01-SENT-1EB67EEC79567373 This is an old book.; U01-SENT-416E1059CA40AAB0 I can see a box.; U01-SENT-C8826F8CEB3B828F I can see a red pen. 原scene refs跨shop/school/home/food等，不能聲稱共同scene evidence，不得合併原場景事實；重新依pilot情境確認刺激/指涉/目標詞，不能以既有sentence ADMITTED等同新教學契約通過；PT-R30 syntactic_role隔離不作判分。R04只做一個My School Bag微情境+一個可比transfer context；優先book/bag/已知詞與小量source-grounded phrases；原Q題幹/答案未取得，標示新研究提示非原QuestionBank。若進行真實語音/圖像須實際提供及驗證，不以文字測聽說。先做可重用素材、任務/提示層級/預期判分/錯誤補救/新情境，文字模擬與真實學生證據分開；不得直接改mastery或有效路徑，原DeepTutor Windows證據仍待。
- 本輪本地稽核交付 V2_R03_Coverage_Readback.json 355614 bytes SHA256 0c41bf2a77949a67be8d3f287ec52decde865160a0aecd9d4fdcf5b21966585c；109 grammar＋784 vocabulary=893 row records＋9 reuse candidates，JSON parse/全文結構readback相等、109 row set等值/unique、118 refs對照、784 source row unique/level A1、9 existing ADMITTED皆通過。此為對話交付稽核資料，非新authority或部署資料；GitHub只追加此既有meeting及來源locator/逐列路由，未提交原始詞彙正文/新平行registry/私有材料包。數據完整性PASS，不代表全量語義/先備/官方完整CEFR細分或Cambridge詞表/所有V1教學內容驗收。R01已引用CEFR及YLE，R03沿用其局部證據，不冒稱本輪重新全文查核或全官方覆蓋。R03=COMPLETE_SCOPED_WITH_RETAINED_GAPS（原24/109/784都accounted，逐詞教學優先級與全量跨標準/實際素材驗收未完，不能凍結課綱或宣稱V2全覆蓋）；允許R04限定pilot研究，非把缺口轉PASS，若進入正式課綱需處理此等未驗項目。AUD01/02/03/06/07/08/09 PASS scoped；AUD04 PARTIAL；AUD05 NOT_TESTED；AUD10依精確回讀；GPT-6.2開發/紀錄/稽核同模型，非獨立第三方。
- V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。MAINLINE_DISTANCE=2（R04/R05研究階段，非教學完成率）。NEXT_SHORT_STEP=V2-R04_InteractiveLearningPilot（限定上述單一情境/重用選定資料；實際互動規格、診斷/補救/撤提示/遷移/保留驗收；無真人或audio證據則對應NOT_TESTED，不造學生結果）；REQUIRED_OPERATOR_ACTION=NONE for design/模拟；實際孩子參與/真實語音及DeepTutor Windows需實際資料後才可驗收。只追加既有meeting，CI/merge以實查為準。

## 39. 追加交握｜PT-R35｜2026-12-08｜V2-R04 Interactive Learning Pilot（文字研究原型）

- 使用者「核准, 下一輪」延續PT-R34，限定My School Bag及Box遷移候選情境，建立可操作的文字試教原型與可追溯的評量、補救、撤提示、再驗證證據。現讀main d42b359b309bf0560d257c7f6cf118505ce39cf9；PR749 OPEN、head ad28b7ebce07950670e511e5ab5c239ab325575d；R03 head English DB CI Readback 48090907309 completed/success（metadata，非教學/執行驗收）。沿用PT-R31–34來源與限制，不改V1或canonical、不大量生題、不開新主線、不解鎖A2；R03未完成的全量CEFR/EVP/YLE與chunks版本問題繼續保留。
- 實際重新讀取對話交付 V2_R03_Coverage_Readback.json 355614 bytes SHA256 0c41bf2a77949a67be8d3f287ec52decde865160a0aecd9d4fdcf5b21966585c，原Unit01 full3805 profile SHA256 a4c33d7c2a460ad5a81397d7ab184b682bc456359fae7c286d168c352258835d；3805唯一ID、R03九筆來源ID/text/admission與原資料精確一致。原句的scene refs不同，不把重組視為原場景證據。仍隔離歷史syntactic_role欄位。原始QuestionBank完整題幹未取得；本輪提示及兩個重組位置句等為研究候選，不宣稱既有核准題或新正式教材。
- 原型 V2-R04-TEXT-01：單一離線自含HTML、確定性有限答案評分及回饋，未調用LLM、未整合DeepTutor、未實作通用AI語意評分。6個主要任務＋4個不同組合再驗證題（10個研究task ID，不是新課次/單元/正式KP）。本輪範圍選擇由開發者提出：B01 a book（311）；B02 an old book（313）；B03 I can see a red pen.（313，允許I see）；B04 The book is in the bag.（311/938/1186/1216，允許有明確指涉的It is...）；T01 an apple（311）；T02 The apple is in the box.（311/938/1186/1216，重組候選）；R01 a bag；R02 a small bag；R03 I can see an old bag.（保留adj operation，重組候選）；R04 The pen is in the bag.（重組候選）。全部10 tasks以原始EGP 5 IDs、EVP 13個來源列及9原句ID lineage核對，所有refs存在，old=6073 EXISTED MANY YEARS、small=9335 LITTLE，未混用AGE/YOUNG義；未宣稱全部EGP 5項的每個語義與完整課程已覆蓋。提示可見中文場景/指定形式；獨立是相對本題無答案提示，不是無情境支援的自發口語。兩個transfer候選為新的文字情境，先前接觸與詞彙先備未驗，答對不等於一般化遷移；同樣不推論整體A1。
- 分開meaning/target_form/assistance/attempt_type/lineage/timestamp；例如an book=meaning PASS/form FAIL；in the bag=meaning PASS/form FAIL（完整句目標），不是溝通錯誤；The book is on the bag.=meaning FAIL/form PASS（子句形式正確，位置不符）；The book are in the bag.=BE agreement候選錯誤；I see a red pen.及已知指涉It is in the bag.為可接受替代；超出有限模式UNKNOWN/MANUAL_REVIEW，不直接判錯或猜弱點；詞義不符只要求核對，不能據單次答案確診詞彙缺口。大小寫/句末標點不評分，非通用拼字/文法/自由寫作診斷。首次無答案提示→錯誤分類提示→再錯示範→新題不帶答案提示；提示後/示範後正確不計獨立證據；新題獨立與先前干預分開；不在遷移題之前透露該題答案、遷移失敗保留待複核、不覆蓋失敗。無固定掌握門檻、無正式learner state、無自動升級。延後保留、聽力、口語、發音、真實學習效果均NOT_TESTED；本輪沒有真人學生。
- 實測：Node v22.16.0執行tests.js 40/40 PASS_SCOPED（10個正確task、錯誤與合理變體、無提示/提示/示範、新題回測、遷移不覆寫、未知答案、來源ID、安全鎖與export等），qa_node.json 3150 bytes SHA256 29ebc944aa37d11f109b6f7beab0f67013f073be3b26f6af75a34bca7560e215。另合成完整13次作答路徑：5次獨立目標證據、4次支援後作答、T01首次目標PASS/T02首次目標FAIL、1待複核T02；SIMULATED_NODE_EVIDENCE.json 14215 bytes SHA256 e40834656eb4bc15eca4f62db23d68a42a7341cd2d9a4ac55915f4834e842d9b，SYNTHETIC_NODE_QA_NOT_LEARNER；非孩子分數或真實學習結果。自含HTML與engine.js/manifest.json內嵌文字一致、原始資料lineage檢查通過，未宣稱瀏覽器操作或資料持久化通過。
- 瀏覽器實測阻斷：實際啟動Linux Chromium/Playwright，file://及loopback HTTP兩種導航均 net::ERR_BLOCKED_BY_ADMINISTRATOR，未進入DOM操作；qa_browser.json 429 bytes SHA256 2f25f95366a11f90cd113a6e93a7a9e58fdecf91fd9d916db2aa20968e2246c9。Browser UAT NOT_TESTED/BLOCKED，Windows NOT_TESTED；不更改安全政策、不把Node PASS當Browser PASS。需在使用者Windows Chrome/Edge開啟HTML實測及匯出。UI含回饋、進度、作答紀錄、JSON匯出與重置；未經實際瀏覽器驗證。重新開啟清除未匯出紀錄，未建立正式持久化引擎。答題只在本機，未設API、外部請求或身份資料採集。
- 實際交付：V2_R04_Interactive_Pilot.zip 21255 bytes SHA256 335d56cacacec590fa7aa1212ff4bbeaf0d1de1077a8cb504e767a23502a5130，9 files、ZIP CRC clean；V2_R04_Interactive_Pilot.html 26453 bytes SHA256 7a928e1968db522720e709bcb932451d9c24270629be7c72dde10a98948ecd40。含自含HTML、manifest、engine.js、tests.js、qa_node、browser_qa.py、qa_browser、合成證據、README。本輪遵守PT-R34只追加既有meeting：一次性研究包在對話交付、不將私有來源樣本或未驗證原型code混入現有GitHub doc PR/正式程式；如採用進入正式實作則GitHub為主，尚未核准正式實作。無新增平行authority。
- R04 verdict=PROTOTYPE_RULE_QA_PASS_BROWSER_UAT_BLOCKED；AUD01/02/03/06/07/08/09 PASS scoped；AUD04 PARTIAL（選定句/詞/有限判分及示例，不代表自由語言全量正確）；AUD05 PARTIAL（合成規則/流程證據，非實際瀏覽器或真人教學）；AUD10以寫入回讀為準。開發/紀錄/稽核均GPT-6.2，非獨立第三方。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。STOP_REASON=BROWSER_UAT_ENVIRONMENT_BLOCKED；MAINLINE_DISTANCE=2（R04未完成瀏覽器驗收，R05未開始）；REQUIRED_OPERATOR_ACTION=Windows解壓開啟HTML，家長測試第一題an book→a book→a bag，續完並匯出V2_R04_LOCAL_EVIDENCE.json，上傳並說明家長/模擬/孩子操作，無須個資。若只有家長操作仍可做UI驗收，真人學生能力成效維持NOT_TESTED。NEXT_SHORT_STEP=V2-R04_WindowsInteractivePilotUATReadback，通過限定原型技術門檻後再進R05原版DeepTutor適用性驗證；原DT-EN-R01B Windows probe仍未取得，非此輪替代；CI/merge以實際查核為準。

## 40. 追加交握｜PT-R36｜2026-12-10｜R04 Partial Local Evidence Readback / Stage Clarification

- 使用者詢問「目前的階段是如何分？」並上傳 V2_R04_LOCAL_EVIDENCE.json。本輪直接讀取附件JSON，schema V2-R04-EVIDENCE-1、pilot V2-R04-TEXT-01、TEXT_ONLY、UNVERIFIED_LOCAL_SESSION；session_started 2026-12-09T23:57:14.898Z；B01 initial attempt 1 answer `a book.`，meaning/target_form PASS、assistance NONE、independent_target_evidence=true，source U01-SENT-10A62FAB4B579AA8、EGP Data row311 ID 1741163708789x105964971324936210、EVP rows233/10862/10875；source_sha256欄位與PT-R35記錄一致（僅附件宣告值核對，未重hash來源包）。index=1/taskId=B02/stage=NONE/completed=false；attempts=1、assisted=0、transfer_first_pass=[]、review_required=[]；操作者身份、先備/曝光未知、learner_outcome NOT_VERIFIED、retention NOT_TESTED、mastery/transfer claim=false。此為部分本機作答及匯出證據，非獨立瀏覽器自動化重跑，不能宣稱完整Windows UAT或真人效果。B02–B04/T01–T02、錯誤補救、撤提示及遷移未測。
- 說明三種不同層次：開發R00–R05（R00–03 scoped complete，R04驗收中，R05未開始）；課程能力發展P0聲音/文字基礎、P1詞彙、P2片語、P3句子、P4互動、P5篇章、P6綜合應用為本輪說明用候選標籤，非正式新七單元、非固定gate，沿用PT-R33二路並行及能力圖；知識點M1辨識/M2受控/M3獨立/M4遷移/M5延後保留（獨立時間軸）沿用先前候選，非CEFR官方分級。此輪不新建課綱或調整程式；原型B/R/T task ID不是能力級別。R04 1/6主要任務有作答證據，不等同全課程或掌握率。
- R04 status=PARTIAL_LOCAL_EVIDENCE_RECEIVED_UAT_INCOMPLETE；V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6；MAINLINE_DISTANCE=2；NEXT_SHORT_STEP=V2-R04_WindowsInteractivePilotUATReadback，請續完六個主要任務及至少一條故意錯誤→提示→新題驗證路徑（若重新開始需另存新session），匯出並註明家長或孩子操作；不為了進度虛構結果。僅既有會議追加，未修改正式課程、程式、gate；新head CI/merge未驗證。AUD01/02/03/06/07/08/09 scoped；AUD04/05 PARTIAL，AUD10以精確回讀為準，同GPT-6.2非獨立第三方。

## 41. 追加交握｜PT-R37｜2026-12-10｜R04 Evidence Replay and Scoped Revalidation

- 使用者「下一輪」，延續PT-R36。本輪未收到新完成session；沿用原上傳V2_R04_LOCAL_EVIDENCE.json，實讀SHA256 c55b7db4e463df8d1143441c0a4141f035dc5a266c84504fa2e3b7116643c9b2。原R04 ZIP SHA256 335d56cacacec590fa7aa1212ff4bbeaf0d1de1077a8cb504e767a23502a5130、HTML 7a928e1968db522720e709bcb932451d9c24270629be7c72dde10a98948ecd40，與PT-R35一致；ZIP CRC clean、9 entries。解壓原包重跑 node tests.js，40/40 PASS_SCOPED。以原manifest及engine.js、附件session_started/attempt timestamps作決定性重播，逐筆submit原始answer，assert.deepEqual(exportEvidence(), uploadedJSON) PASS（整份結構相等），並實際重算R03 JSON及3805 sentence pool SHA256與manifest相等、ZIP內HTML與獨立HTML hash相等，四項replay/hash checks全true。僅證明此一筆紀錄與規則及來源一致，不是驗證操作者身份或防偽簽章。仍B01一筆、B02待答、completed=false，不能把合成測試冒充使用者後續作答。
- 重新執行原browser_qa.py，Chromium loopback HTTP Page.goto net::ERR_BLOCKED_BY_ADMINISTRATOR（port38931），未進入DOM測試，0項已執行；不繞過管理政策，不宣稱Windows UAT PASS。本輪未改原始HTML/engine/manifest、不新增ZIP或平行原型、不寫learner state。原本地DT_EN_R01B_EVIDENCE_20261208_143003_432797.zip僅376-byte result.json，FAIL_OR_BLOCKED、steps=[]、GCC Linux Python3.13.5、Requires Windows Python 3.11–3.14，為既有負向環境證據，不是新Windows upstream實測，DeepTutor runtime仍0/6。
- GitHub preflight main d42b359b309bf0560d257c7f6cf118505ce39cf9；PR749 OPEN unmerged、head 8370431730c0cec2d926d262a10b56a143df082d；PT-R36 head English DB CI Readback run48435626486 completed/success（非教學或browser證據）。本輪僅追加既有會議，未修改main。AUD01/02/03/06/07/08/09 scoped PASS；AUD04/05 PARTIAL；AUD10以寫入回讀為準；同GPT-6.2非獨立第三方。R04=PARTIAL_LOCAL_EVIDENCE_REPLAY_PASS_UAT_INCOMPLETE，STOP_REASON=INCOMPLETE_LOCAL_UAT_AND_BROWSER_POLICY，MAINLINE_DISTANCE=2（仍4/6 research stages complete），V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。NEXT_SHORT_STEP=V2-R04_WindowsInteractivePilotUATReadback；現有版本不需重新下載/安裝，若頁面尚開啟可從B02續做並故意觸發一次錯誤→提示→正確→新題；若已關閉則新session重新完成，不需保留舊進度或提交真實孩子資料。取得6主要任務及至少一條補救路徑、完成匯出再做完整規則重播，然後R05；不再無變更反覆執行相同容器browser test。真人學習/音訊/延後保留仍NOT_TESTED。此head CI/merge未預宣稱。

## 42. 追加交握｜PT-R38｜2026-12-10｜R04 AI UAT Photo Tester

- 使用者核准下一輪並提出AI測試員以拍照模式實際完整操作正確/錯誤各狀態，檢查所有回覆。採開發者（原型/測試規格）、自動化操作測試員（真實瀏覽器UI fill/click/screenshot/export）、監督稽核員（對照題意、錯誤原因、回饋、畫面、狀態轉移及證據）的三角色契約。現階段同GPT-6.2撰寫規格及稽核，非獨立第三方；測試員是GPT編製的確定性Playwright操作腳本，非已接入能自由推理的LLM代理。不可將engine assertion或模擬圖當真實畫面；截圖需經語意稽核才宣稱回饋教學適切。日後同一類UI測試優先自動化，不要求家長逐題反覆答題。
- 實讀PT-R37原HTML/engine.js/manifest.json/tests.js/browser_qa.py，HTML SHA256 7a928e1968db522720e709bcb932451d9c24270629be7c72dde10a98948ecd40 未修改。以有限規則可定義的八類答案結果（TARGET_MET、ARTICLE_SELECTION、CLAUSE_INCOMPLETE、BE_AGREEMENT、LOCATION_MEANING、MEANING_OR_LEXICAL_REVIEW、MEANING_REVIEW、MANUAL_REVIEW）及流程階段構造12個獨立session、136次作答，含全部10 task IDs、初次正確、提示後正確、示範後正確、示範後仍錯及再驗證失敗、直接未知、提示/示範後未知、不同詞義/位置/漏冠詞/否定/短答、遷移正確/錯誤/未知；非全自然語言或全組合排列窮舉。另UI預定檢查空白/純空白、maxlength屬性、送出後disabled、防上一題答案殘留、原始JSON下載、reset取消/確認、mobile overflow、頁面例外及非本機請求。注意原engine在PROMPT/MODEL後MANUAL_REVIEW會直接advance，不觸發新題：如實列入當前預期行為，需稽核是否符合教學契約，未在本輪擅自修正。其他真實視覺與教學問題留待截圖。
- build_plan.py以人工指定預期category/meaning/form/assistance/action/feedback/review list；check_plan.js對原engine逐次驗證136/136 PASS_SCOPED_ENGINE_ONLY，原tests.js 40/40 PASS，Python py_compile PASS，ZIP CRC clean。plan SHA256 f44d3fdd33f552988e70838a82ac014fe6317488db7c9b81f6ac61741960752b；runner SHA256 b8ebfd8e232c8a1925f1a2d174a297ebd9a336b3ee6c137dcae32a9ee801cc7b。runner不直接呼叫engine或注入DOM修改，只以UI操作與讀取檢查，保存作答前/回饋後完整JPEG畫面、逐步log、原始下載JSON、SHA256 manifest、report；成功預計289張截圖（136*2+12 completion+5 blank/whitespace/reset cancel/reset confirm/mobile），失敗也輸出證據。Windows Chrome或Edge，Python/Playwright；若缺Playwright，bat可於專用venv安裝固定1.51.0（需網路/pip），不下載瀏覽器、不呼叫外部LLM或正式學習狀態。無實際Windows或真實截圖證據，本輪腳本只通過語法與計畫/engine測試；不能預稱Browser PASS。瀏覽器連線現只有讀取tab功能，且無pilot tab；既有容器政策阻斷不反覆重跑或繞過。
- 交付 V2_R04_AI_UAT_PhotoTester.zip 27769 bytes SHA256 973c231721731855d94a675eb35da8d43013b2b84fd7543da7bda48d5713c40d，12 files；保留原HTML、manifest、engine、tests，另加QA harness/plan/readme。一次性研究驗收包交付對話，依既有只追加meeting範圍未混入正式V1 code，若後續採用作長期QA再納入GitHub正式開發。原型語意稽核待實際上傳的R04_AI_UAT_EVIDENCE_*.zip，不得假造照片或把自動化合成作答當孩子學習成果。R04狀態=AI_UAT_PLAN_VALIDATED_BROWSER_EVIDENCE_PENDING；MAINLINE_DISTANCE=2；V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。NEXT_SHORT_STEP=V2-R04_AI_UAT_PhotoEvidenceReadback（由家長只需執行bat一次，不需手動作答；收到ZIP後逐回饋、畫面、狀態、來源與教學意義稽核，必要才修復；再進R05）。AUD04/05 PARTIAL；AUD10以寫入回讀為準；此head CI/merge未驗。

## 43. 追加交握｜PT-R39｜2026-12-10｜R04 Windows Photo UAT Evidence Readback

- 使用者肯定矩陣自動化優於反覆人工操作，並上傳 R04_AI_UAT_EVIDENCE_20261210_004533_470382.zip。沿用PT-R38三角色契約；固定測試矩陣、實際UI操作、截圖、結構化輸出、獨立預期值及回讀稽核為後續QA方向；不等同自由語言全域窮舉或真人學習效果。現有腳本是確定性自動化、非自主LLM測試代理，同GPT-6.2開發與稽核並非獨立第三方。
- 本輪直接讀取上傳ZIP SHA256 462838adebfe32af8ba6aa3b81cf0f8f062c47c4cc79199ed304f2a54fb77414，CRC clean、304 entries（289 JPEG+15 JSON）。report.json 為 SYNTHETIC_BROWSER_QA_NOT_LEARNER、win32 Chrome 158.0.8127.108、PASS_SCOPED_BROWSER_UAT、errors=[]、12 completed scenarios/136 verified submissions/289 screenshots；開始00:45:33.470382、結束00:46:38.498695 UTC（按報告約65秒）；原HTML及plan hash宣告與PT-R38相符。全部289圖逐檔實算SHA256/bytes與screenshot_manifest一致且PIL解碼成功。272作答前後圖、12完成圖、5額外blank/whitespace/reset cancel/reset confirm/mobile圖；非全289張人工逐圖視覺驗收。
- 本輪重讀原plan.json與12 RAW_EXPORT、136 step_log，逐項比對task/answer/category/meaning/target_form/assistance/independent/independent_target_evidence、實際回饋字串、預期action、UI紀錄列、圖檔存在、reviewRequired與completed，全部相符；使用原engine.js/manifest、原始時間戳重新submit全部136答案，12/12完整export assert.deepStrictEqual PASS。合成結果：TARGET_MET70（獨立符合目標52、支援後符合目標18）；ARTICLE_SELECTION25、MANUAL_REVIEW14、CLAUSE_INCOMPLETE11、BE_AGREEMENT9、LOCATION_MEANING3、MEANING_OR_LEXICAL_REVIEW3、MEANING_REVIEW1；42次支援後作答、24 transfer first pass中20符合目標/4未符合（不是學生遷移率）；action NEXT60/HINT30/REASSESS_NEW_ITEM22/COMPLETE12/MODEL12。S04失敗路徑10待複核，S05/S06/S07各4、S12兩項，共24 review entries，未遺失；不改learner state。
- 視覺及語意稽核：逐讀136回饋文字，共19種不同文字；從每種第一例原實測截圖裁切拼接後直接目視19張回饋畫面，另目視6張完成/reset/mobile代表畫面（25張不同圖），顯示正常/錯誤/提示/示範/再驗證/複核與預期相符，未見代表畫面重大截斷或流程錯置；不是289張逐圖視覺全審，其他圖只做完整性/對應檢查。保留四個教學改良事項：①S02 B03僅"a red pen"被回覆「意思已表達」，其實只表達物件、缺少「我看見」事件，宜將partial meaning與完整意思分離，不能用目前雙值meaning擴張到通用自由回答評估。②B02 a old book→R02 a small bag僅驗證同一名詞片語family的不同音首，不能證明原本an+母音錯誤已克服；補強應依錯誤子構件選不同詞、同一目標音首並可加對比，先驗詞彙先備。③S06/S07在提示/示範後未知答案仍直接advance，reviewRequired有保留，屬既有設計不是資料遺失，但正式導師需待複核→診斷/重新取證的閉環，避免把流程結束當作學會；S04全錯完成頁保留10待複核。④示範句末英文句點又加中文句號（S03 B03/B04），可在正式實作修正。以上不修改原型或另開大型修復線；R04是有限文字研究原型，已證明自動化操作、記錄及有限回饋流程，非完整教學語意/全量自然回答通過。
- R04=COMPLETE_SCOPED_BROWSER_UAT_WITH_PEDAGOGICAL_FINDINGS；可結束原型技術驗收並帶缺口進R05適用性比較，不提升為正式教材/有效路徑。AUD04/05 PARTIAL（代表圖及所有已定義測試文字、非真實學習）；AUD10以精確回讀為準。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6、learner/audio/delayed retention NOT_TESTED。MAINLINE_DISTANCE=1（R05研究階段，5/6 scoped）；NEXT_SHORT_STEP=V2-R05_DeepTutorApplicabilityValidation（先讀原DT-EN-R01B probe狀態，針對上述缺口與G1–G6評估原版/適配，不虛構上游運行證據，不直接切換正式課程）。後續自動化優先：維持固定矩陣；僅在有變更或風險時執行對應範圍，重大里程碑完整回歸；禁止每個小任務都要求家長重新手動作答。本輪PR749 OPEN unmerged，前一head 3d4e8f1ed7c203e43d947d50c203ae7917c91850 CI run48441640902 success，非本輪CI。只追加原meeting，未修改V1程式與原試教包。

## 44. 追加交握｜PT-R40｜2026-12-10｜English AI-QA-LOOP V1 Governance Adoption

- 使用者提供圍棋專案 AI-QA-LOOP V1 方法（unit/integration、E2E、visual testing/regression、domain-specific validation、LLM-as-a-Judge、deterministic/continuous testing、三方治理、風險矩陣、探索發現轉永久回歸、證據庫、小任務集中本機驗收），明示「參考這個方法, 然後用在這個英文專案」。本輪採用的是使用者所提供方法與本專案既有PT-R38/39實測，非重新查證使用者摘錄的外部工具/研究引文。保留原AUD01–10及既有開發/紀錄/稽核，不新增平行架構。
- 實讀 AGENTS.md blob 43726547da6a6939ec1c367560bc0fa8fd56d9ba、原 docs/governance/ENGLISH_GRAMMAR_PROJECT_GOVERNANCE.md blob c869ae4eb2fabd136252047cf3e16b33a91f540b，沿用既有文件鏈與scope/release/CI/content admission契約。本輪將英文版 AI-QA-LOOP V1 追加至上述governance §11（11.1五層/三角色、11.2 QA-01–10、11.3英文matrix/oracle、11.4 evidence/release）。commit a8a68c7a028e9582e8db0c153dee18ea046d283a，blob 23373f443c7ea7e7e8d7aa13b95fde437e745bf4，全文精確回讀且既有§1–10前綴保留；AGENTS原已指向此治理文件，無需重複規則。只在既有PR749分支寫入，main未改，未自動merge。這是使用者核准的QA方法治理，不是新正式課綱、掌握率、學生分級或發布門檻的變更。
- QA-01分開程式/E2E/語意/真實學習/各modalities；QA-02固定版本、來源ID、初態、seed（適用才記）、操作及預期，覆蓋有界關鍵狀態；QA-03真實截圖對應操作與文字/紀錄，圖檔完整性、直接目視、visual regression（需基準）分開；QA-04獨立指定語言oracle與可接受變體，EGP/EVP/CEFR/YLE用途不同，不以產品輸出反生期待值；QA-05提示/示範、自然度、部分語意、答案洩漏、精確錯誤子構件補救、新題先備及獨立再測；QA-06探索發現確認後納入永久回歸（尚非已部署自主LLM agent）；QA-07既有FullFix/保留失敗/同矩陣及受影響回歸；QA-08監督拒絕權、judge校準/不確定保留複核；QA-09 EDU-FIRST風險分組、邊界及代表組合、不笛卡兒積或額外平台；QA-10小任務集中批次、局部測試、整合/發布門檻完整適用回歸，不重複人工Windows及未變更blocked環境，不豁免必要gate。三方職責可由同GPT-6.2執行不同pass，非獨立人類專家；Playwright是確定性操作員。不得用文字答案或ASR轉寫冒充聽說/發音實證。
- 英文矩陣維度：source sense/grammar operation/level/prereq/skill；正確、合理替代表達、部分語意、form與meaning分離、拼字、語境指涉/不明、空白；NONE/CONTEXT/PROMPT/MODEL/ANSWER；初答/重錯/提示/示範/撤提示/匹配新題/複核解決；independent/controlled/transfer/delayed、曝光/先備、navigation/reset/export/persistence/level lock（適用時）。可規則化的答案優先確定性oracle；自由回答由來源、task-specific rubric、已知正反例及模糊案例校準judge，不能自動判定未知答案錯誤或掌握。原同引擎重播只證明一致，不是獨立oracle。沿用現有evidence包而非新registry，實際UI/trace/feedback/raw exports/hash/expected-actual/defect/retest、必要持久化及語意稽核，未適用N/A；私有資料不進repo。
- 既有R04基線PT-R39：12/12 browser paths、136/136 scripted submissions、289/289 image integrity、12/12 same-engine export replay、19種文字/25張直接目視代表圖；不能重標為289張全目視、visual regression、完全獨立oracle、真實learner或全自然語言正確。四項finding保留為後續適用驗收：EDU01 部分語意（a red pen缺事件）、EDU02 匹配an母音構件而非只a small bag（新組合、先備及對比）、EDU03 unknown→待複核→診斷/補救→再取證，不把advance/completion當mastery、UI01示範標點。R05先按G1–G6讀原版DeepTutor及實證狀況，評估這些條件是否原版支援/需適配/缺證據；後續只有核准實作才加入實際測例。不得先重寫R04、另開大型QA開發線或聲稱DeepTutor驗收。
- 本輪docs-only，未修改任何教材、runtime、原試教包、AGENTS或canonical validator，不適用新的程式/UI測試；舊R04結果只是既有基線。未實作通用exploratory agent、跨版本visual regression或獨立英文判分引擎。ENGLISH_GRAMMAR_STATUS=DOCS_ONLY_CI_NOT_VERIFIED（當下新head CI未讀）；AUD01/02/03/06/07/08/09 scoped，AUD04/05保留R04 PARTIAL與新方法未實測，AUD10依寫入回讀。R04仍COMPLETE_SCOPED，V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6、MAINLINE_DISTANCE=1；NEXT_SHORT_STEP=V2-R05_DeepTutorApplicabilityValidation；現階段不要求再跑已通過的R04 Windows矩陣。治理方法已寫入PR749待合併，未聲稱main生效或任何新的技術門檻PASS。

## 45. 追加交握｜PT-R41｜2026-12-10｜Live-style English Tutor Guidance Evidence / No Mandatory Hint Ladder

- 使用者明示圍棋只能參考、不一定要多級Hint，詢問GPT Live如何引導及模型統計。本輪澄清PT-R40回覆的H1/H2/H3是說明用候選案例，非核准教學順序、UI要求或新增gate；不採用固定三級Hint作英文教學契約。AI-QA-LOOP §11仍有效（該條文本身未要求三級），沿用現有治理，不另建文件/QA平台。英文應以溝通目標、學生反應、具體語言操作及先備決定支援；有明確任務的受控練習仍可使用提示/句框/示範，但順序及次數不硬鎖，直接示範可合理用於未學知識，不能把模仿當獨立能力。語意部分正確/合理變體/不明分開，不將所有短答判錯。
- 本輪公開來源查證：OpenAI GPT-Live prompting https://developers.openai.com/api/docs/guides/live-prompting （搜尋摘錄示例一次提示後給思考時間、可控制教法；全文open受阻）；voice help https://help.openai.com/en/articles/20001274-chatgpt-voice （Live 1.1/Quip）；Study Mode https://openai.com/index/chatgpt-study-mode/ （引導、理解檢查）；Live evaluation https://developers.openai.com/cookbook/examples/audio/voice_agent_evaluation （搜尋摘錄：語音互動及推理/任務品質分開、非確定性重複代表情境、延遲/打斷，全文open受阻）。GPT-Live-1.1 system card頁可定位但open受阻；未取得專屬兒童A1英文教學策略分布、最佳hint數、公開內部策略權重或本專案模型比較數據。不以自然對話偏好或通用指令遵從分數推論兒童語言習得。
- SLA證據：Lyster & Saito 2010 https://doi.org/10.1017/S0272263109990520 15 classroom studies/N827，口語糾正回饋有效且prompts平均效果大於recasts（來源摘要，非強制每次prompt）；Dan Brown 2016 https://doi.org/10.1177/1362168814563200 觀察研究統合，recasts57%、prompts30%、其他13%（餘數計算），文法錯誤43%是另一分類軸；是教師使用比例、非成功率/最佳配額/GPT-Live統計。Van de Pol et al. 2010 https://doi.org/10.1007/s10648-010-9127-6 支援三特徵contingency/fading/transfer of responsibility。Hou & Min ReCALL online2025/issue2026 https://doi.org/10.1017/S0958344025100268 實讀全文摘要/結論/footnote，16 studies/89 effect sizes/g=.61，目標導向/meaning constraint/mixed modalities相關調節，是否有CF未顯著調節，主要是非GenAI規則式系統；不能用以推定GPT-Live效益或固定提示層。Wu & Li 2024 https://doi.org/10.1007/s40299-024-00853-2 21 studies(2008–2023), g=.648,95%CI[.406,.891]，實讀摘要、全文付費限制；非兒童A1或特定Live模型實驗。g為標準化效果量非百分比。OpenAI Learning Outcomes Measurement Suite https://openai.com/index/understanding-ai-and-learning-outcomes/ 實讀官方文章，300+大學生隨機分派study mode A/B及no-AI control，microeconomics約相對15%較高分，neuroscience未能區分於control，初期結果非小學生英文及長期證據；重點是model behavior、learner response、longitudinal outcome分離。
- 候選R05 guidance behavior（不是新固定流程/多級hint）：自然對話時可接受適切短答，以擴句引導/自然重述(recast)延續情境；目標形式練習時優先提供可自我修正的短prompt，需確認詞義/問題理解先clarify，初學未知可直接teach/model，學生停頓給時間、答對可撤支援或改變情境；遇到不明則review，不能根據單次錯誤確診。可用六類教學行為標記：clarification, elicitation/expansion, recast, metalinguistic cue, explicit model/correction, continue/no intervention；非互斥官方分類、無固定順序配額，實際可合併/切換。自然對話任務與focused form任務分開，提示內容、是否洩漏答案、學生首答及修正、獨立新題與長期保留分開記錄；未取得音訊不能判發音，真人效果另驗。前期PT-R29、R02/M1–5契約保持。
- 比較建議：R05在既有My School Bag/Box與R04 EDU01–03/UI01上比較固定規則原型、原版DeepTutor、Live-style適配候選（文字先行，真實語音另驗），先評來源/目標正確、回饋適切、答案洩漏、支援與獨立性分離、matched retest、待複核閉環。模型非確定性需同一案例重複、記版本/提示/輸入/輸出/分母/不確定與人工校準；只在核准適用性範圍，無預定固定比例、成功門檻、新API/新代理開發或全面真人試驗。合成模型行為與實際學生自修/遷移/延後保留數據不可混合。R04已驗收之136 deterministic回歸繼續有效於原版，不推論Live式教學通過。
- 本輪docs-only研究與使用者決議記錄，未改§11、V1/V2程式、教材、原試教包或正式掌握/發布gate。PR749 OPEN unmerged，前head 6b9aa527c0fce8c4885b515138e3fa2d69d59ce4 CI run48444517460 completed/success（前head metadata，不是本輪教學證據）。AUD03 scoped research（上述全文存取限制），AUD04/05 PARTIAL/NOT_TESTED，新模型統計未實測；AUD10依寫入回讀。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6、MAINLINE_DISTANCE=1；NEXT_SHORT_STEP=V2-R05_DeepTutorApplicabilityValidation，保留原G1–G6及四缺陷，將自適應對話適切性納入比較，不新增固定Hint gate。新head CI/merge尚未驗證。

## 46. 追加交握｜PT-R42｜2026-12-10｜V2-R05 DeepTutor Applicability — Source Audit and Isolated Upstream Execution

- 使用者「下一輪」，依PT-R41進R05，沿用§11 AI-QA-LOOP及不強制Hint階梯。只比較固定R04與原版DeepTutor/Live-style候選適配，不實作新正式課程或API整合。PR749 OPEN unmerged、head 5f322f766e6621144777b3a5cc00aa40281a614b、base d42b359b309bf0560d257c7f6cf118505ce39cf9；前head CI run48445740759 completed/success（workflow metadata）。本輪直接重開R04原ZIP manifest全部10 task及Windows evidence report（win32 Chrome、12 scenarios/136 submissions/289 screenshots、SYNTHETIC_BROWSER_QA_NOT_LEARNER）；視覺/語意範圍沿用PT-R39，不冒稱再次逐圖全審。原DT_EN_R01B_Operator_Probe.zip CRC clean 5 entries，實讀README/snapshot；既有負向 evidence DT_EN_R01B_EVIDENCE_20261208_143003_432797.zip 僅result.json、steps=[]、FAIL_OR_BLOCKED、Requires Windows Python 3.11–3.14、GCC Linux Python3.13.5，非成功Windows/上游安裝證據。容器本輪DNS對github.com/codeload.github.com/pypi.org均Temporary failure in name resolution，不重試完整下載、不繞過環境。無新Windows原版probe、API/LLM/voice運行。
- 實讀上游固定commit 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6（不是宣稱最新版）：deeptutor/learning/models.py blob c3a492fad1c99f624d0f724730f8b7b3e84efd86 L25–156,181–213,546–589；policy.py af06b9cc4d2fac93b3f3277b35edebc7726ae457 L35–54,75–127,173–205,314–423；objective_relations.py 87361ecb09169d9a6f8c662e4f256b88bd0b68a0 L72–130；topic_generation.py 29dc7f4cfa6e5dc5bf3b1bb3321f613b7acb2821 L300–440；api/routers/mastery_path.py f5fddc335b87468a1989a8ab8a0d8a93a66f626f L609–667；semantic_assessment.py 37b79dd7202ba46406eab2abe4f7e0e81aca0529 L50–106,186–245,270–319；scheduler.py 4685863c36b045a283b2ab002658b9965f130160 L309–415；storage.py 7b9cab88b2faa9c1269e17a3fdb9d3d6adb700b0 L472–533；capabilities/mastery/prompts/en/mastery_loop.yaml 367108c2f100ce20345da50c357a6cf5bef00495，L107–128、157及相關段落；lesson_evidence.py cd34806a1dfc1e60a524b8030b13970d2f429bb8 等本輪回讀。上游測試文件 test_language_course_prompts.py 4b4b70231404b34242503e3253c5a24b87afd061 與 test_mastery_pass_and_partial_completion.py 8326a051254220041377b391c86cfd6406c1edd2（讀測例，未執行這些pytest）。所有上述路徑可由 https://github.com/HKUDS/DeepTutor/tree/2f3eada2f7e756d8ff1efa0045722357b6ecd3a6 反查。
- G1（STATIC_PARTIAL）：KnowledgePoint有id/type/module_id/prerequisite_ids/topic_source_ids，extra=ignore，缺英語特定skill/sense/operation/證據類型；create_topic/materialize_modules新ID按path/module/kp生成，原ID不直接照搬，須確定性映射及來源版本核對。objective_relations檢查未知source/未知prereq、自依賴、循環，僅結構。policy.next_objective L314–423 優先pending→due review→module/KP order first unmastered→complete，該函式未直接以prerequisite_ids篩選可選知識點；不據此宣稱全系統所有工具都不查先備。需在正式英語適配驗證hard component vs supports/scaffold、並行/已知能力直接診斷，不把全部候選邊直接轉成嚴格先備或重建24序。
- G2（STATIC_PARTIAL）：TopicSource可持有資料來源/metadata，source_id/topic_source_ids與quote/evidence contract有用，lesson_evidence註明非科學真偽獨立驗證；bind_question依來源與題答匹配，仍需英語權威層校驗到EGP source ID/EVP sense/approved item/sentence/版本digest，未取原QuestionBank完整題幹/答案，不能以RAG找到相似句當正式權威或另建資料庫。
- G3（STATIC_PARTIAL）：exact_verdict對stored answer/accepted_answers可casefold精確接受，空白/不明choice ungraded；其餘非確定語義交judge_answers，rubric提示接受paraphrases、查negation、partial meaningful incomplete、ungraded ambiguous、缺項及feedback，輸出correct/partial/incorrect/ungraded；該通用verdict與QuizAttempt並非英語所需meaning/form/task_success各自分欄及具體error operation，不能因有partial就宣稱EDU01已解。需保留例句/場景、合理變體、部分語意及語法分開。QuizAttempt independent/assistance_used/void/completes_question_id支持區分協助與補答；independent_outcomes本函式依independent/not voided，而非另讀assistance_used，適配須驗兩欄一致及各寫入路徑。未執行judge實際模型輸出。
- G4（STATIC_PARTIAL）：mastery_loop已提倡更換教法、先備解釋、clarification、different supported example、無強制每次出題、保留教學偏好與未掌握；有partial followup及pending explanation儲存。semantic_assessment._refuse_restatement比對同objective/source/answer與stem，拒已答對的重述，但不足以保證matched subcomponent、詞彙先備或真正陌生遷移。不能以原R02 a small bag證明an錯誤克服。EDU03需驗ungraded→澄清/複核→補救→再取證與完成狀態，不能只看提示字串。原版語言課程prompt L157傾向以reply language寫instructions/stem，保留target language examples及先隱藏翻譯；非兒童沉浸/Live自然互動的實測證據。無固定三級Hint要求，保留使用者PT-R41決議。
- G5（STATIC_PARTIAL）：LearningStore有mastery.sqlite3、PRAGMA journal_mode=WAL、revision/event及pending explanation；scheduler使用review time/stability/difficulty/retrievability並處理同session及間隔，與延後保留證據分開方向相容；未重跑交易/重啟/復原/跨session或確認學習成效，不能宣稱現成適合M5或特定記憶演算法官方認證。
- G6（STATIC_PARTIAL / FULL ADOPTION NOT APPROVED）：R04為已實測的有界固定規則browser baseline；DeepTutor原版具通用教學/評量/管理能力的source evidence；Live-style候選為前輪研究支持的動態教學行為，未實際呼叫GPT-Live/DeepTutor模型，不得作實證比較。優先考慮部分重用、authority/English task-specific oracle/evidence由原專案管控；不把通用mastery、排序、來源權威、learner override直接變成正式能力與A2 gate。policy.is_mastered可接受learner_mastery_overrides（報告區分system/learner），本專案不能用自述代替證據。所有G1–G6 runtime仍0/6，非六項FAIL或不相容。
- 實際隔離執行上游原 mastery.py：由connector精確全文重建1589 bytes、重新計算git blob SHA1 95d1e87b549a78138af735b21f66c74e455711a6 與上游完全一致，在Linux Python3.13.5直接import原compute_mastery，9/9 numeric assertions PASS（非mock/改寫）：empty→0、[1]→.5、[1,1]→.8、[1,1,1]→1、[.5]*5→.5、[1,1,1,1,0]→.75、[0,1,1,1,1]→.875、[0]*20+[1]*5→1、[1,1,1,1,.5]→.875。last5 weights (.5,.7,.85,.95,1)，1/2筆cap .5/.8；policy.py MEMORY/PROCEDURE threshold .9、CONCEPT/DESIGN qualitative、gate_was_cleared保留歷史曾達門檻（void可撤銷，後續錯誤進review），以上gate為原碼/上游測例閱讀，不是本輪實際執行policy service。三次正確即可score1不代表三次即完整英文掌握，無詞彙變化、獨立/遷移/時間等資訊的單值計算不可直接作M1–M5。隔離數值測試不是完整app啟動、API、存儲或learner證據。未安裝新依賴/改V1。
- 下一批待測的最小English-specific acceptance cases（不是實際模型輸出或已凍結新教材）：L01 同一回答a red pen，在What can you see?自然問答允許適切短答，B03完整句任務則PARTIAL meaning/FAIL target form；L02 B03 I see a red pen.合理變體保留；L03 B03 I can see an red pen.語意PASS、冠詞FAIL；L04 B02 a old book→自我修正/必要示範→撤答案支援an old bag（候選且先備確認）→a small bag對比；L05 B04 The book is on the bag.句型form PASS/位置meaning FAIL，核對in/on再練；L06 B04 It is in the bag.需已知指涉，未知時先澄清不硬判；L07 R04未知答案於支援後仍未知→保留原始答案/未評定、複核與新證據，不自動mastery；L08 示範標點及協助後重答不計獨立，後續新題/時隔證據另記。來源為R04 manifest B02/B03/B04/R02及PT-R39四finding，an old bag係候選新組合，非原approved item；無新增fixed Hint levels或配額。測量模型行為、來源/任務適切、回答錯分、答案洩漏、matched retest與review closure；實際模型重複試驗/不同模型統計仍NOT_TESTED，不以GPT-6.2自寫案例當Live成效。
- R05=SOURCE_AUDIT_AND_ISOLATED_MASTERY_QA_PASS_RUNTIME_PENDING；建議部分重用作候選，不直接全套採用/自行重造。MAINLINE_DISTANCE=1（前5/6 scoped complete，R05尚未實測完整），V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6。NEXT_SHORT_STEP=DT-EN-R01B_OriginalDeepTutor_Windows_UpstreamProbe_Readback：已有的原probe在隔離Windows執行一次 RUN_DT_EN_R01B_WINDOWS.bat，回傳證據ZIP；不重跑R04或新增QA平台，不需手動逐題作答。probe僅安裝及上游pytest，PASS_UPSTREAM_TESTS_ONLY不能代替G1–G6，之後以必要的最小集成證據作採用決策；若安裝成本/依賴/權限不合適則記BLOCKED而非強制採用。AUD04/05 PARTIAL、AUD10依寫入回讀；本輪僅追加原meeting，不修改main/教材/runtime/掌握門檻或提交上游原碼；新head CI/merge未驗證。

## 47. 追加交握｜PT-R43｜2026-12-10｜DT-EN-R01B Windows Probe Readback — Git Transport Blocked

- 使用者「換你檢查」並上傳 DT_EN_R01B_EVIDENCE_20261210_093130_559853.zip。本輪直接讀取1002 bytes，SHA256 fbebf6247b567817d30f6373915a5b16b171e88770003c1cd1adf97a6e359f0b，ZIP CRC clean、4 entries：git_fetch.log 102 bytes、git_init.log 165、git_remote.log 0、result.json 607。result pin=2f3eada2f7e756d8ff1efa0045722357b6ecd3a6（與原probe相同），Python 3.12.4 MSC v.1940 AMD64；git_init exit0、git_remote exit0、git_fetch exit128；status FAIL_OR_BLOCKED，error git_fetch failed:128。實際log: fatal: unable to access 'https://github.com/HKUDS/DeepTutor.git/': Recv failure: Connection was reset。已通過原probe的Windows/Python/Git存在前置分支；不推論全部Windows相容性或依賴可用。根因只定位到Git HTTPS transport reset，尚不能確定是遠端/網路/代理/防火牆等哪一方。
- 實讀既有DT_EN_R01B_Operator_Probe.zip內probe.py：必須git fetch指定PIN→detached checkout→rev-parse身份比對→venv→requirements/full.txt→editable install→pip pytest/check→四個上游測試文件；本輪在fetch即停止，沒有verified_commit、未執行checkout/venv/pip/pytest，live_import/live_api/learner_effect=NOT_TESTED、external_model_calls=NOT_REQUESTED。這是Windows真實連線失敗證據，不是DeepTutor測試失敗或不適用的證明。無須重跑R04、原9項隔離mastery數值測試或不變的相同git下載流程。
- NEXT_SHORT_STEP=DT-EN-R01B_SourceAcquisitionFullFix_Then_UpstreamProbe：保持原pin及測試範圍，分離源碼取得與安裝驗證，提供GitHub固定commit archive/local archive替代路徑，先核對可信來源的git tree/blob及必要文件/完整性，再執行隔離依賴與原測試；單純ZIP名稱、解壓成功或自行算hash不足以證明commit一致。不得改用任意最新版、關閉TLS驗證、繞過網管政策；替代輸入若無可信完整identity或依賴無法取得則如實BLOCKED。尚未實作新的probe/下載archive，本輪僅讀回與根因定位；若下載不可解決，按R05原決策評估放棄整套運行、只選擇可驗證組件，不將外部環境修復膨脹成新主線。
- PR749 OPEN unmerged，head 29ddf0b49d010edc8d7373b54888f37c449d73bb、base d42b359b309bf0560d257c7f6cf118505ce39cf9；前head CI run48447670691 completed/success（metadata，非本次Windows測試）。僅追加原meeting，未改原probe/V1/V2程式/教材/門檻。R05=SOURCE_AUDIT_COMPLETE_RUNTIME_BLOCKED，STOP_REASON=UPSTREAM_GIT_TRANSPORT_RESET，MAINLINE_DISTANCE=1（5/6 research scoped）；V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6；保留PT-R42 G1–G6與L01–08、PT-R41 no mandatory Hint ladder。AUD04/05 PARTIAL/NOT_TESTED，AUD10依精確回讀；本輪docs-only新head CI/merge未驗證。

## 48. 追加交握｜PT-R44｜2026-12-10｜DT-EN-R01B Source Acquisition FullFix

- 使用者「下一輪」延續PT-R43 Git transport reset。直接重讀原DT_EN_R01B_Operator_Probe.zip內probe.py/BAT/README，保留PIN 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6、Windows Python3.11–3.14、隔離venv、requirements/full.txt、editable install、pytest/pip check與原四個上游測試檔（test_models.py/test_objective_relations.py/test_policy.py/test_scheduler.py）。原Git fetch路徑改為本機固定ZIP優先，否則官方codeload HTTPS下載；明確--archive及--verify-only選項；不重試同一Git fetch、不關TLS驗證、不改上游原碼、不引入Node/LLM/API/正式學生資料。預設一次執行驗證及原測試，不要求先另外verify-only。下載成功驗證後優先留存固定名稱ZIP，下一次可直接用。
- 獨立可信來源：GitHub connector GET https://api.github.com/repos/HKUDS/DeepTutor/git/commits/2f3eada2f7e756d8ff1efa0045722357b6ecd3a6 回傳相同commit、tree 586aa41a04302ba70dd7ca7017b8308efa2fe31b；GET https://api.github.com/repos/HKUDS/DeepTutor/git/trees/586aa41a04302ba70dd7ca7017b8308efa2fe31b?recursive=1 回傳相同root、truncated=false，6161 entries（5472 blobs=5468 100644+4 100755，689 trees，145023508 bytes），無symlink/submodule、無mp4 paths、無大小寫碰撞/Windows保留字路徑。4 executable paths明確記入source_authority.json與verifier：.github/scripts/maintainer-commands.mjs、.github/scripts/pr-labeler.mjs、scripts/hooks/pre-commit、tests/api/test_auth_password.py。讀.gitattributes blob190d25bd78cadd9464a008356b99d15b555fe100（mp4 LFS，實際tree無mp4；無export-ignore/subst）、requirements/full.txt blobba99aa363649194b72610be6e69d99763b6cb567、pyproject.toml blobd6b56f495a4b0ead2318951a4af3cfc3afa69f8c、build_metadata.py bloba9f9157ea2cc1f688cf0184e9811ef34bde41f03（版本取deeptutor/__version__.py，不依賴git tag）、setup.py blobd8efa1e690a25fd8bef4a5fb1e2be758199f98a7。這是來源metadata實讀，不是已下載整份ZIP。原ZIP約145MB為未壓縮tree blob bytes，不是網路ZIP容量。
- source_verify.py 使用原始bytes算Git blob SHA1與正確mode/排序/nested tree SHA1，比對固定root tree、檔數/目錄數/總bytes；不信任ZIP檔名、archive comment或自算ZIP hash作唯一commit證據。拒絕路徑穿越、絕對/保留字、重複/大小寫碰撞、非regular entry、額外空目錄、檔數/bytes/mode/tree失配；先全量驗證才解壓至新目錄，每檔寫入後重讀blob校驗。下載限制200MiB、讀取timeout與900秒檢查；僅官方codeload HTTPS，不關SSL。網路、ZIP identity與pip/pytest步驟分開報告。source_mode LOCAL_ARCHIVE/OFFICIAL_CODELOAD；PASS_SOURCE_IDENTITY_ONLY / PASS_UPSTREAM_TESTS_ONLY / FAIL_OR_BLOCKED各自界定；不上傳source/venv/學生資料，只交付log及身份結果。原sample/snapshot不自動匯入。若上游ZIP內容不完整或經改行尾/其他變換，fail closed；本輪沒有直接下載官方archive或實測Windows extraction/pip/上游pytest，不能提前聲稱取得來源成功。若官方archive及明確本機輸入均無法取得，停止擴大連線修復，回到R05部分重用決策。
- 實際執行 Python unittest 20/20 PASS（獨立git write-tree合成fixture比較、flat/wrapped/explicit directories、UTF8/binary、篡改同容量、缺/多檔、錯tree/mode、重複/大小寫及implicit dir碰撞、traversal/drive/reserved/symlink、空目錄、損壞/CRC、既有destination保護）。py_compile PASS；Linux platform guard負向測試exit1、steps=[]、Requires Windows Python 3.11–3.14，證明不冒充Windows；非完整上游/真實archive測試。新交付 DT_EN_R01B_SourceAcquisitionFullFix.zip 14317 bytes SHA256 4e2566c120f189e1fdea2ebb562a413f315e2c57f4e18d2217ba89b4c32621e3，9 files CRC clean；probe.py SHA256 b6034dd95907f8e3201f7160753d8f06890b3a67005940ef69ad647b84a8e85b、source_verify.py 965fd339dcec3be478a90a0dc8fe262c9e7fbff5d544287a99cc0909735093de。含README、source_authority.json、test_source_verify.py、qa_source_verify.log、BAT與原snapshot/sample；一次性研究probe交付對話、原V1/正式程式不變，不混入現有docs PR，不新建平行QA架構。依賴安裝仍需正常PyPI連線，未預修未知問題；使用者可先查看log敏感資訊再上傳。
- 現讀PR749 OPEN unmerged，head9374bccf5a1515685986ba773ddd3ad33bd46a8b、base d42b359b309bf0560d257c7f6cf118505ce39cf9；前head CI run48450103426 completed/success（metadata）。本輪只追加既有meeting，未改正式教材/runtime/threshold或A2 gate。R05=SOURCE_ACQUISITION_FIX_LOCAL_QA_PASS_WINDOWS_PENDING；原Git transport blocker尚未有真實替代下載PASS，DEEPTUTOR_RUNTIME=0/6、V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、MAINLINE_DISTANCE=1（5/6研究限定完成）。NEXT_SHORT_STEP=DT-EN-R01B_SourceAcquisitionFullFix_WindowsEvidenceReadback：使用新版BAT一次自動下載/核驗/測試，回傳DT_EN_R01B_EVIDENCE_*.zip；若需本機ZIP則使用官方固定連結或--archive。不重跑R04及相同Git transport，不另開大支線。AUD04/05未新增教學實證，AUD10依回讀；新head CI/merge未驗。

## 49. 追加交握｜PT-R45｜2026-12-10｜DT-EN-R01B Archive Identity PASS / Windows Install Path Blocker

- 使用者「換你檢查」上傳 DT_EN_R01B_EVIDENCE_20261210_095502_233895.zip，11090 bytes SHA256 cbd55199b46d6165ae8c7f6ce4513c93e23f5748e1428b4bee9ddb9af03e64f7，直接讀取CRC clean，4 entries: archive_identity.json 355 bytes、pip_requirements.log 58484、result.json 1140、venv.log 0。result source_mode=LOCAL_ARCHIVE；pin 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6、verified_tree 586aa41a04302ba70dd7ca7017b8308efa2fe31b、5472 files/689 dirs/145023508 bytes、extracted_blob_readback=5472、FULL_GIT_TREE_MATCH、archive_sha256 f4a8e9fe9da27a7a274033f04ff45414c243aa880fbd541540799d3658595677；兩份JSON身份欄一致，與PT-R44可信上游tree metadata相符。判定原source acquisition替代路徑已取得真實Windows PASS證據；本輪收到的是驗證報告，不是原始碼archive本身，未獨立重hash原始碼全部bytes。
- Python3.12.4 AMD64，archive_identity exit0、venv exit0、pip_requirements exit1。pip log 已下載/快取並進入 Installing collected packages，但未出現 Successfully installed；唯一ERROR行705為 OSError [Errno 2] No such file or directory，anthropic/types/beta/organization/claude_code/managed_settings/beta_claude_code_managed_settings_organization_mode_param.py 安裝路徑。實際從log以Python literal_eval還原完整路徑，263 UTF-16 units/characters，最長component 60；pip明示 Windows Long Path support 可能未啟用。高可信路徑長度疑義，尚未以縮短路徑成功重跑驗明因果，也未查本機registry/其他檔案系統干擾。不將Errno2解釋成套件缺檔、PyPI transport失敗、DeepTutor incompatibility或缺API key。faiss-cpu markers為正常條件略過，pip升級notice非失敗原因。未進入pip_editable/pip_pytest/pip_check/upstream_tests；live_import/live_api/learner_effect NOT_TESTED，external_model_calls NOT_REQUESTED。
- 重讀原FullFix包probe.py/README：work固定為BASE/work_timestamp，venv在該目錄下；README早已建議解壓至C:\DTProbe，現有失敗實際在多層長路徑。將相同suffix改以 C:\DTProbe\work_timestamp 計算為185 characters，比原263短78。下一步不改probe、不修改registry、不安裝其他版本、不重下載已取得的archive；將原工具9檔重新解壓/複製至可寫的短路徑（如 C:\DTProbe 或同等短目錄），複製原完整DeepTutor固定commit ZIP同目錄（或--archive指定原ZIP），執行同BAT一次，在新work及乾淨venv安裝；不搬移或重用半完成venv，正常pip cache可重用但不保證所有依賴無需網路。若新短路徑仍失敗，依新log評估剩餘依賴/路徑問題；不為全套安裝無限延長研究，考慮有界局部重用。此次只稽核及提出操作方案，未在Windows實跑縮短路徑、未改原工具或安裝任何套件。
- PR749 OPEN unmerged，head 8d7741d26dd29aaeb089a809e39ff2ca6bde0534，base d42b359b309bf0560d257c7f6cf118505ce39cf9；前head CI run48451995982 completed/success（metadata）。本輪只追加原meeting，不改V1/V2/正式QA、教材、掌握門檻或A2 gate。R05=PINNED_SOURCE_IDENTITY_PASS_DEPENDENCY_INSTALL_BLOCKED；STOP_REASON=WINDOWS_INSTALL_LONG_PATH_SUSPECTED；NEXT_SHORT_STEP=DT-EN-R01B_ShortPath_UpstreamProbe_Readback；MAINLINE_DISTANCE=1，5/6 scoped research complete，DEEPTUTOR_RUNTIME=0/6，V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED。AUD04/05保留未驗，AUD10依回讀；新head CI/merge未驗。

## 50. 追加交握｜PT-R46｜2026-12-10｜DT-EN-R01B Install PASS / Test Dependency Gap / Bounded Stop Decision

- 使用者「若不行是否考慮放棄安裝?」並上傳 DT_EN_R01B_EVIDENCE_20261210_102448_157571.zip。直接實讀11882 bytes SHA256 3bf1fa27b353679483ada7eaa2552bf803e3b938c3556ebdbe66df0d935f4cbd；CRC clean，8 entries。archive_identity/result一致：pin 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6、tree 586aa41a04302ba70dd7ca7017b8308efa2fe31b、5472/5472 extracted blobs、689 dirs、145023508 bytes、archive SHA256 f4a8e9fe9da27a7a274033f04ff45414c243aa880fbd541540799d3658595677，與PT-R45一致（本輪僅重讀驗證報告，未持有原archive全部bytes）。Python3.12.4 AMD64，archive_identity/venv/pip_requirements/pip_editable/pip_pytest/pip_check均exit0，6/7步驟完成；pip_requirements.log 明示 Successfully installed，editable log 明示 Successfully installed deeptutor-1.7.5，pytest9.2.0，pip_check.log No broken requirements found. 安裝已成功；實際路徑仍在原使用者多層目錄但工具子目錄縮短，非證明移至C:\DTProbe或唯一長路徑因果。
- upstream_tests exit4，log僅 ERROR: Unknown config option: asyncio_default_fixture_loop_scope / no tests ran in 1.76s。實讀原FullFix probe.py確認只pip install pytest，遺漏上游測試plugin。重新查固定commit pyproject.toml blob d6b56f495a4b0ead2318951a4af3cfc3afa69f8c L76、284–301，含strict-config與asyncio_default_fixture_loop_scope="function"；requirements/dev.txt blob4442bec830a135edbd45b1cb88c6efbce7b2d8d1列pytest>=7.0.0、pytest-asyncio>=0.23.0、pytest-timeout>=2.3.1。高可信測試依賴遺漏，需實際補plugin才確認；pip check只證明已安裝套件宣告依賴相容，不證明dev plugins齊備。尚無上游測例執行結果，live_import/API/learner_effect NOT_TESTED、external_model_calls NOT_REQUESTED。責任為本方probe測試依賴未完整納入，非據此判定上游程式錯誤。
- 建議有界終止策略，待使用者決定：不再重新下載/安裝整套，不改上游版本/config或取消strict gate；利用已成功的work_20261210_102448_157571/venv，只補原dev契約所需pytest-asyncio、pytest-timeout，重跑原四個測試檔一次（保持隔離home、移除繼承API credentials、不呼叫模型），記plugin實際版本與exit code。若仍阻斷或耗費超出必要範圍，停止整套DeepTutor安裝/整合研究，保留已驗證來源及局部候選功能，依R05作是否重用的決策，不把上游完整環境當英文專案不可替代的依賴。此為建議界限，非宣稱使用者已核准取消完整安裝或已執行補裝。若使用者選擇立即停止，也可如實記為full integration NOT_ADOPTED、未驗證項保留，回到英文主線。上游測試即使PASS仍不能直接作G1–G6全驗收。
- PR749 OPEN unmerged，head09739576d955f93765153777e72a150d2d25fef2，前head CI run48455713025 completed/success（metadata）。本輪只稽核及追加既有meeting，未修改任何教材、程式或新測試包、未進行Windows實際plugin補裝；R05=UPSTREAM_INSTALL_PASS_TEST_CONFIG_BLOCKED；DEEPTUTOR_RUNTIME=0/6（英文適用性完整驗收），V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、MAINLINE_DISTANCE=1；NEXT_SHORT_STEP=DT-EN-R01B_ExistingVenv_TestPluginRetry_Or_CloseFullInstall（建議優先有界一次補裝重測，若不採用則直接作局部重用結案）；AUD04/05未新增教學實證、AUD10依回讀，新head CI/merge未驗。

## 51. 追加交握｜PT-R47｜2026-12-10｜DT-EN-R01B Final Existing-Venv Test Retry

- 使用者「好, 最後一次嘗試」，核准PT-R46有界重試；只補測試依賴，失敗即停止完整DeepTutor安裝/整合研究，不把外部框架變成必要依賴。本輪重讀上次實際上傳DT_EN_R01B_EVIDENCE_20261210_102448_157571.zip的result/identity/pip_pytest/pip_editable/upstream_tests及原FullFix probe/BAT，確認DeepTutor1.7.5 editable、pytest9.2.0、pip_check exit0、upstream_tests exit4 no tests ran Unknown config option asyncio_default_fixture_loop_scope；work_20261210_102448_157571現成環境須重用。不得重新下載來源/建立venv/安裝整套或移除strict config。
- 由GitHub固定PIN 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6回讀六個原檔：pyproject.toml d6b56f495a4b0ead2318951a4af3cfc3afa69f8c、requirements/dev.txt 4442bec830a135edbd45b1cb88c6efbce7b2d8d1、deeptutor/learning/tests/test_models.py 3669f6498a301b7cc3052b3f9caa2a938183f5be、test_objective_relations.py 1645bc62a6529a8b68d1891d2cb1b281a6b0644b、test_policy.py 4b8fe1c79caaeb2de63c13d8773d7596176d7f17、test_scheduler.py fe51d408cfd86b2928ae18c1ecd74554b81de8cd。驗證先前完整tree receipt（不是重hash全部原始碼）及上述6檔的實際git blob，已安裝venv prefix、editable source path及版本；只補pytest-asyncio>=0.24.0（為loop-scope config支援，原dev下限0.23.0）、pytest-timeout>=2.3.1，--no-deps避免更新其他套件，pip check與原四測試strict config一次；記錄實際版本、exit及positive passed count；成功後重核6檔。不擅自調整upstream測試或正式課程。清理繼承的常見憑證與pytest overrides、隔離DEEPTUTOR_HOME；無要求外部模型/API/服務，但未實際監測網路呼叫。安裝兩plugin仍需可用PyPI或cache。
- 新交付 DT_EN_R01B_FinalTestRetry.zip 6467 bytes SHA256 1605918949922699e181a9c79720904c17bff4af0eb73ac9910cc5322126150d，5 entries CRC clean；retry.py SHA256 87fe93d5158bdbfeff5eb8eac567f32699efa7115f2eff7a0777e8800fa060dd；RUN_FINAL_TEST_RETRY_WINDOWS.bat、README.txt、test_retry.py、qa_retry.log。Python py_compile PASS，unittest 8/8 PASS（包含實讀上次真實ZIP receipt、合成receipt及錯誤receipt/steps/error、source bytes篡改、一次性marker、環境清理），Linux guard exit1 steps=[] retry_consumed=false（非Windows成功證據）。Windows實際補裝、原四上游測試、模型及G1–G6尚未執行。marker在前置成功且開始補裝前以exclusive create寫入既有work，阻止同work再次消耗重試；preflight未進補裝則不消耗。補裝或測試失敗停止完整整合研究，不再另開修復任務；成功也只PASS_UPSTREAM_TESTS_ONLY，不等同英文適用性或全套採用。
- 使用方式：把新ZIP內容解壓至原DT_EN_R01B_SAcquisitionFix工具目錄（與既有work_20261210_102448_157571同層），執行RUN_FINAL_TEST_RETRY_WINDOWS.bat，或--work明確指向該舊work，回傳DT_EN_R01B_FINAL_EVIDENCE_*.zip；不移動/刪除既有環境。PR749 OPEN unmerged、前head a4d0250f92630e4d011410093cc17a678313866d CI run48460457417 completed/success（metadata）。本輪僅追加原meeting及對話一次性工具，不改V1/V2教材、runtime或掌握門檻，不將私有log/上游源碼提交repo。R05=FINAL_RETRY_TOOL_LOCAL_QA_PASS_WINDOWS_PENDING；MAINLINE_DISTANCE=1，DEEPTUTOR_RUNTIME=0/6，V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED；RETRY_BUDGET=1 APPROVED（尚未消耗）；NEXT_SHORT_STEP=DT-EN-R01B_FinalTestRetry_EvidenceReadback_Then_R05Decision。AUD04/05未新增教學實證、AUD10依精確回讀，新head CI/merge未驗。

## 52. 追加交握｜PT-R48｜2026-12-10｜R05 Decision Closeout — Full DeepTutor Integration Not Adopted

- 使用者上傳 DT_EN_R01B_FINAL_EVIDENCE_20261210_113116_022023(1).zip（接續PT-R47最後一次嘗試）。直接實讀1427 bytes，SHA256 2f20139a5bbdd0d1f2a56be30caa33a35eabdcbd30ced489cf9acef452c47b01，CRC clean，2 entries：existing_venv.log 204 bytes、result.json 2187 bytes。status FAIL_OR_BLOCKED、disposition PREFLIGHT_BLOCKED_NO_INSTALL_ATTEMPT、retry_consumed=false；只有existing_venv subprocess exit0，外層條件未通過，error Existing installation does not match PT-R46。Python3.12.4 AMD64、deeptutor1.7.5、pytest9.2.0、venv_match=true、editable=false、source_path_match=false。prior_source_identity維持原pin 2f3eada2f7e756d8ff1efa0045722357b6ecd3a6/tree586aa41a04302ba70dd7ca7017b8308efa2fe31b/5472 blobs/689 dirs/145023508 bytes，archive SHA256 f4a8e9fe9da27a7a274033f04ff45414c243aa880fbd541540799d3658595677；六個test_config_blobs_before全與PT-R47固定值一致。這些為本機報告回讀，非本輪重hash全部原始碼。未補plugin、未跑四個上游測試、未重新下載/安裝；live_import/API/learner_effect NOT_TESTED、external_model_calls NOT_REQUESTED。
- 本輪另實讀PT-R46原ZIP pip_editable.log，確有Successfully built/installed deeptutor-1.7.5及editable wheel檔名；實讀本方retry.py L74–77、113，從source cwd執行importlib.metadata.distribution('deeptutor').read_text('direct_url.json')，以dir_info.editable及file URL路徑比對做嚴格前置。可能有source-local metadata影響distribution選取或其他metadata差異，但報告不含選中的metadata路徑/原始direct_url.json，不能確診，更不能推論使用者移動/破壞環境或DeepTutor不相容。此為預檢身分條件未確認，不是上游pytest FAIL。保留前次安裝成功歷史證據，不重標本次為安裝成功或測試通過。
- 執行PT-R46/47使用者核准的有界停止決策：雖工具內部retry_consumed=false（未進實際plugin安裝），最後一次操作嘗試已返回BLOCKED；不以marker尚未消耗為由再要求使用者修復/重測。FULL_INTEGRATION=NOT_ADOPTED_FOR_CURRENT_PROJECT，STOP_EXTERNAL_INSTALL_RESEARCH=true；不刪除使用者環境，不作永久排除上游未來價值的斷言。R05以採用決策結案（COMPLETE_SCOPED_DECISION_WITH_RUNTIME_NOT_VERIFIED），不是原先G1–G6 runtime gate PASS；6/6前期研究階段已產出限定範圍決策，原DeepTutor runtime 0/6，V2正式產品未完成。原R05採用分支的未驗證項保留，不再是目前不採用完整框架方案的必要前置。
- 採用決策依據PT-R42源碼及隔離compute_mastery 9/9、PT-R39實際R04 12/136/289證據：KEEP既有英文權威/能力圖譜/已驗證sentence assets/QA框架；參考DeepTutor KnowledgePoint/source/progress/assistance/void/partial/ungraded/retention事件等結構與source-grounded teaching prompt；間隔複習/SQLite等僅候選局部機制，未取得原模組整合PASS，不直接拷貝或宣稱重用已完成。DO NOT ADOPT原module-order next_objective為英語先備控制、原90%/last5 mastery公式為正式升級標準、learner override為能力證據、整套前後端/外部依賴為必需。保留PT-R41動態教學，不強制Hint層、不把短答一概判錯；PT-R42 L01–08及PT-R39 EDU01–03/UI01為下一個英文原型的有限研究驗收案例，不能當新正式教材或已執行模型輸出。真實Live/LLM比較、音訊、真人學習、延後保留仍未實測。
- 建議回到唯一英文主線 NEXT_SHORT_STEP=V2_EnglishTutor_R04GapClosure_And_LiveStyleTextPrototype（下一個待核准的有界實作里程碑，不另立正式新課綱或預先展開多階段開發）：延用既有R04/來源IDs，先按task goal分離meaning/form/communicative success，修matched reassessment、unknown review閉環及標點，沿用136回歸對未改行為並在受核准變更處明示新oracle，L01–08作適用性案例。文字引導先行，模型輸出與確定性模擬分開；不新增API服務/完整語音平台/獨立QA平台、不宣稱LIVE runtime或真人效果。待核准才改原型；本輪不實作。前期研究距離0（R05決策完成），產品開發距離UNKNOWN（尚未核准後續完整實作範圍），不得以6/6研究結案宣稱產品100%。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED。
- PR749 OPEN unmerged，前head a535129410698607a7d958cdda91f94029fd5d15、base d42b359b309bf0560d257c7f6cf118505ce39cf9，前head CI run48464331468 completed/success（metadata）。本輪docs-only追加原meeting，無新程式測試適用；未改main/V1/V2教材/程式/治理標準或安裝環境。AUD04/05保留PARTIAL/NOT_TESTED，AUD10依回讀；新head CI/merge未驗。ENGLISH_GRAMMAR_STATUS=DOCS_ONLY_CI_NOT_VERIFIED；RETRY_POLICY=CLOSED_BY_OPERATOR_BOUNDARY，REQUIRED_OPERATOR_ACTION=NONE（無再安裝要求）。

## 53. 追加交握｜PT-R49｜2026-12-10｜V2-R04R1 English Tutor Gap Closure and Live-style Text Research Prototype

- 使用者「下一輪」核准PT-R48有界英文原型里程碑。停止DeepTutor外部安裝，FULL_INTEGRATION=NOT_ADOPTED維持。實讀原V2_R04_AI_UAT_PhotoTester.zip內HTML/engine/manifest/tests/plan/runner，原HTML SHA256 7a928e1968db522720e709bcb932451d9c24270629be7c72dde10a98948ecd40、plan f44d3fdd33f552988e70838a82ac014fe6317488db7c9b81f6ac61741960752b，凍結原檔及原136完整sequence expectations。實讀並重新計算原V2_R03_Coverage_Readback.json及Unit01 3805句池hash，與原manifest兩個source_sha256相符；逐項比對14個任務EGP row/id、EVP rows存在、source_assets的9個句ID/text/ADMITTED及原10任務所有原字段KEEP。新增四個research-only task：R02V an old bag（B02 an+old母音匹配，原R02 a small bag為子音對比）、R03A I can see a small bag.（B03 a+子音冠詞錯誤的候選重組）、C01 What can you see?、C02 Where is it?（固定中文想像情境的自然短答，非無限制對話）。兩個重組保留既有來源ID，EVP639 bag/6073 old EXISTED MANY YEARS/9335 small LITTLE等已回讀；非新正式句資產、詞彙先備與曝光NOT_VERIFIED。
- 實作successor.js及新版standalone HTML：FORM六主要任務保持，MEANING兩情境文字問答分開選擇；meaning/target_form/communication/task_met分欄，B03短答PARTIAL/FAIL、自然問答C01合理短答PASS/NOT_REQUIRED、不授獨立文法證據；合理 I see 仍接受；正確意思但錯冠詞可在自然問答recast；明知指涉允許it，未明指涉評分入口REFERENCE_UNCLEAR（用測例clone驗，非新UI任務）。引導依已知錯誤或自述不知道可直接model，unknown先clarify、後仍未知保留PENDING_HUMAN及可用新題rechecks；已知錯誤改變可更換cue，而非強制三級Hint。Model英文示範單列保留原標點。支援後作答不計獨立形式證據，新題保留reassessment_of/role、prior_intervention、prior exposure UNKNOWN及詞彙先備未驗。Review原始答案不因新題答對而改判；可用probe才再取證，T01/T02首次遷移或自然問答無適當probe者仍待人工複核，不宣稱真人審核功能/所有unknown閉環完成。保留transfer_first_pass、mastery_claim/transfer_claim=false、delayed_retention NOT_TESTED，無正式learner write。有限exact/pattern文字判定仍可能漏合理答案或多重錯誤，不替代實際LLM語意判定；沒有Live、API、語音、持久化或真實學生效果。
- 實際Node及Python QA：原40/40 unit、原12 paths/136/136完整flow回歸全部通過；新版156/156（136歷史score samples、20新行為/邊界測試，含L01–L08，125原meaning維持、11意圖性PARTIAL改判，含10個clause short及1個詞義描述錯；form/category/pass皆維持原score基線）。新版9條固定風險矩陣73/73 exact action/feedback/records等引擎比對，獨立手寫預期build_plan_r1.py不呼叫產品引擎；verify_all.py重跑四組實際PASS。沒有把原136 full-flow直接當新版browser 136 PASS。真實Linux Playwright Chromium144.0.7559.96本輪在早期同輪HTML hash0490c192ed6a34813ca3268ff58cfb38ac95fa7c528340accd0afca33d7dae69 的第一個Page.goto被管理政策ERR_BLOCKED_BY_ADMINISTRATOR，0 submissions/0 screenshots；未重試同一政策或繞過。最終小改動（移除多餘baseline clock、補回transfer_first_pass/evidence_type/prerequisite欄及清理重複label）已重跑verify_all.py，未再實跑被阻擋browser。final HTML SHA256 b83bbc085136926b0680dbeaba956d5fb252bd73b1e0808d048658e6e3794356，Git blob fdfd99d50d0cc9cfc13085a61c4a8f5340fa15d3；QA package V2_R04R1_EnglishTutor_QA.zip 58103 bytes SHA256 5c526b3f17dee6c5fd6957e6f6fc74ca1484b64a12baf4a196e34f895b6340ef，25 files CRC clean；JSON source snapshot逐檔精確hash。Windows一次性RUN_R04R1_UAT_WINDOWS.bat（既有Chrome/Edge、本機Playwright或專用venv安裝）將9 sessions/73 submissions/162預期screenshots及原始export封裝R04R1_UAT_EVIDENCE_*.zip，尚未實際Windows跑或目視。不須人工逐題操作或每小改動重跑。
- 本輪依GitHub為主要code權威，新增單一有界研究分支 research/v2-r04r1-text-prototype，from原main d42b359b309bf0560d257c7f6cf118505ce39cf9；不混入既有docs PR749，不改main/V1或建立第二個教學平台。先HTML commit77e42866c61533b5eb107fdd32c165ba4766ea71，再精確同步完整25檔程式/原基線/QA/tests/plan/readme至research/v2/r04r1/，commit ca0a2bdbfed9457634444adf177b24c89ca52fce、tree501f7a4c09f8438b81a5ca44c915fdb8138ada67，逐檔Git blob 25/25 match，HTML及qa_combined.json再回讀一致；沒有提交真人私有紀錄。此研究分支未開PR/未合併，code push CI readback=[]（若空則未取得workflow，不宣稱CI PASS）。前docs head238bf485a352f7a9e48e8c104ae149f9d426e179 CI48465345897 completed/success（metadata）；PR749 OPEN unmerged。既有meeting追加記錄，本輪新docs head CI尚未驗。
- R04R1=IMPLEMENTED_ENGINE_QA_PASS_BROWSER_PENDING；前期研究6/6決策完成，當前原型里程碑剩一個實際browser/evidence review gate，MAINLINE_DISTANCE=1（只指本里程碑，正式產品整體UNKNOWN）。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_RUNTIME=0/6、REAL_LIVE_MODEL=NOT_TESTED、LEARNER_OUTCOME=NOT_TESTED。AUD04/05 PARTIAL（已核對合成有限內容及引擎，實際新版畫面/教學及真人未驗），AUD10依回讀；不得把同GPT-6.2編寫及稽核當獨立專家。NEXT_SHORT_STEP=V2-R04R1_ConsolidatedBrowserUAT_EvidenceReadback：一次執行新版BAT，回傳R04R1_UAT_EVIDENCE_*.zip，對照固定73條目、實際畫面、匯出/重播及語意引導，必要僅修受影響缺陷。不再延長外部框架研究，未經核准不新增語音/API/完整LLM judge/正式課程。

## 54. 追加交握｜PT-R50｜2026-12-10｜R04R1 Consolidated Browser UAT Readback and Pedagogical Findings

- 使用者上傳 R04R1_UAT_EVIDENCE_20261210_050425_029327.zip（接續PT-R49），本輪直接讀取11362150 bytes，SHA256 d27be5d564f5c8e28d59398e6ebf2a262706fb5d579f056acc1b8ccec851ae54，CRC clean、174 entries=162 JPEG+12 JSON（9 raw exports、report/step_log/screenshot_manifest）。report R04R1-BROWSER-UAT-1、win32 Chrome158.0.8127.108、SYNTHETIC_BROWSER_QA_NOT_LEARNER、started20261210_050425_029327 ended2026-12-10T05:05:15.349357+00:00（約50秒）、9 completed scenarios、73 verified submissions、162 screenshots、errors=[]、PASS_SCOPED_BROWSER_UAT；原report視覺語意審核PENDING_MODEL_REVIEW，本輪以下另行readback，不改原證據。
- 重新讀取原交付 V2_R04R1_EnglishTutor_QA.zip SHA256 5c526b3f17dee6c5fd6957e6f6fc74ca1484b64a12baf4a196e34f895b6340ef，report HTML SHA256 b83bbc085136926b0680dbeaba956d5fb252bd73b1e0808d048658e6e3794356、plan SHA256 72755240a32008fbc12d50cb74791d120b03647aa5fd0acf64d0216e2a5e5123 與ZIP內容一致。GitHub code commit ca0a2bdbfed9457634444adf177b24c89ca52fce 四個關鍵blob與本輪本機原始bytes計算完全一致：plan.json 9e804ee30899a53c3d372d6f73e346a87b7246be、manifest.json efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354、successor.js 4f34e896b58382eef5d2aae22f396867d3c26f19、HTML fdfd99d50d0cc9cfc13085a61c4a8f5340fa15d3。162/162 JPEG path/bytes/SHA256/PIL decode符合，無額外圖檔；146 before/feedback+9 completed+7 blank/whitespace/reset cancel/reset confirm/mobile/mode cancel/mode confirm。
- 實際Python逐一核對73 step_log與原plan的scenario/step/expected、raw export所有expected欄、UI feedback/history/metrics/behavior、source_ids/egp_refs/evp_rows及source_sha256與manifest、圖檔引用、completed/mode、review及recheck關聯、無mastery/transfer宣稱、先備及曝光未驗。另用原successor.js Node v22.16.0，以原session_started/attempt timestamps重播9/9完整export精確deepEqual（同引擎一致性非獨立oracle）。所有73回饋文字逐項讀取，18種獨特回饋、20種回饋/三軸/行為組合；直接目視20代表feedback及16其他畫面（接觸表以畫面上方為主，未逐張全尺寸目視162張或展開所有history），畫面顯示與記錄相符，原標點重複問題在已檢視model/recast案例未重現；非跨版pixel visual regression。
- 73次合成作答：TARGET_MET49、ARTICLE_SELECTION9、CLAUSE_INCOMPLETE2、MANUAL_REVIEW7、BE_AGREEMENT3、LOCATION_MEANING1、COMMUNICATION_MET2；meaning PASS64/PARTIAL1/UNKNOWN7/FAIL1；form PASS50/FAIL14/UNKNOWN7/NOT_REQUIRED2；task_met52/73，independent_target_evidence41，支援後作答14（PROMPT9/MODEL3/CLARIFICATION2），NONE59，非真人表現率；自然對話4次均communication PASS且0次獨立文法達標；14個transfer首次作答12 pass/2 fail（合成，不是陌生遷移率）。行為CONTINUE51/CUE8/EXPAND1/MODEL3/REVIEW7/CLARIFY2/RECAST1；是固定矩陣覆蓋計數，不是Live模型選擇機率或應採比例。R1S01–09 attempts 6/11/10/12/11/9/2/2/10，review 0/0/0/2/3/2/0/0/1（共8項），completion不誤標掌握。
- EDU01/B03 a red pen→PARTIAL meaning/FAIL form，C01自然問答 A red pen.→PASS meaning/NOT_REQUIRED form，實證不同目標可區分；EDU02 R1S02 B02 a old book→cue→an old book(PROMPT)→R02V an old bag→R02 a small bag，兩個新組合均達標且不把支援後原題算獨立；R1S03 B03冠詞錯→R03A同子音再測。僅證明匹配新組合與對比，未證明不同母音詞彙/真陌生/延遲學習。EDU03 R1S04 unknown after support、R1S05 fail recheck、R1S09澄清後成功均保存原PENDING_HUMAN，後續新題不回寫原答案；R1S06 transfer兩次未達標仍有review。此為待複核/新證據連結PASS，未有人工resolution或所有任務完整補救。EDU04/05 R1S07短答自然繼續、R1S08 I see an red pen.→自然重述、R1S03 I don't know→直接示範，R1S06位置錯轉句子不完整→更換線索；非固定三級Hint。UI01示範英文句子單列，已目視標點正常。
- 本輪新發現兩個有限契約改善項目，非否定73/73 scoped UAT：F01 R1S06 step5 B04 明確完整句任務回答in the bag，meaning PASS/form FAIL/communication PASS；B03 a red pen為PARTIAL/FAIL。因位置語境已明確指涉，短答的溝通PASS有合理性，不直接判成錯誤；但需界定meaning究竟是獨立完整命題或語境可恢復資訊，使跨題語意欄位一致，不能只靠同一字串/語意百分比比較；保留已有政策及反例，下一個模型評量rubric明示兩軸，未核准前不改歷史分數。F02 R1S08 C01 RECAST action NEXT，C02 prior_intervention=false；實讀successor.js rec.prior_intervention只辨識先前assistance_level及HINT/MODEL/CLARIFY actions，未計RECAST。自然重述是先前教學介入，需記錄介入類型/是否與後續目標相關；不應把C02無當題支援改成非獨立作答，只修介入歷程定義/標記。現有兩自然題本來不計獨立文法達標，未造成掌握誤升級。以上為實證/契約缺口，下一輪在既有有限範圍修訂或適配，不再反覆擴大規則引擎。
- R04R1=COMPLETE_SCOPED_BROWSER_UAT_WITH_FINDINGS；原PT-R49引擎40/136/156/73基線保持，實際新版73/73 browser PASS，視覺/教學語意僅上述範圍。AUD04/05 PARTIAL（模型/真人/音訊/長期未測及F01/F02），AUD10依精確回讀。研究6/6決策、R04R1實測里程碑距離0，正式產品距離UNKNOWN。V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、DEEPTUTOR_FULL_INTEGRATION NOT_ADOPTED、REAL_LIVE_MODEL NOT_TESTED。原研究程式未修改；不再要求重跑已通過Windows矩陣。
- NEXT_SHORT_STEP=V2_EnglishTutor_BoundedTextModelGuidanceEvaluation：下一輪以現有14 tasks/8類L01–08及實際73回饋作基準，在不依賴DeepTutor、不建立新平台、無API key/費用或真人語音試驗的前提下，優先設計有界的文字導師評估：固定情境及資料來源、明確區分task goal/meaning/form/contextual communication、介入型態與相關性、可接受變體/未知答案、無答案洩漏、matched retest、評量與教學回饋分離；確認F01/F02與模型比較需要的oracle再做有限模型行為測試。GPT-6.2同一對話生成/稽核僅作合成示範，不能宣稱真正GPT-Live或多模型獨立比較。若需外部模型/API或正式新課程另取核准；小改動先局部QA，下個整合里程碑才集中本機驗收。此為下一步建議，未實作。
- 本輪PR749 OPEN unmerged，head ddb0e0141eb990a9e78b77584bf7de02ef736dd4，前head CI run48472951166 completed/success（metadata）；code push runs=[]，未聲稱CI PASS或合併。只追加既有meeting，不修改正式教材/runtime或研究程式，不上傳完整證據含圖至repo；本輪新docs head CI尚未驗。

## 55. 追加交握｜PT-R51｜2026-12-10｜Bounded Text Guidance Evaluation and Headless-first Policy

- 使用者要求維持無視窗瀏覽器，不因截圖漏圖強制開啟Chrome，並「下一輪」延續PT-R50唯一主線。回讀固定R04R1 code commit ca0a2bdbfed9457634444adf177b24c89ca52fce 的manifest efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354、successor.js 4f34e896b58382eef5d2aae22f396867d3c26f19、legacy_engine.js 254317e3db15fad575974d4afe8f7180dc497c9e、plan.json 9e804ee30899a53c3d372d6f73e346a87b7246be、runner run_uat_r1.py 1ccfd62a46e85306a3e4e85e5000d7b6134299e8；本機原QA ZIP與4個關鍵來源bytes一致，原QA ZIP SHA256 5c526b3f17dee6c5fd6957e6f6fc74ca1484b64a12baf4a196e34f895b6340ef，原Windows evidence ZIP SHA256 d27be5d564f5c8e28d59398e6ebf2a262706fb5d579f056acc1b8ccec851ae54，CRC、73 step records/pass、HTML及plan身份回讀；沿用PT-R50的9/73/162與直接目視36/162證據，未重跑瀏覽器或重做全圖稽核。原runner --headless為store_true（未設即headed），既有report未記launch mode，不能推斷上次模式。原162預期固定節點已全取得，非所有事件覆蓋；此次追加§11.5 Headless-first observation policy，保留QA-01–10，下一個適用runner預設headless/記模式及渲染條件、依DOM/畫面ready有限等待、不為人類觀看強制slow_mo、不繞過安全政策；scenario/action/state/event逐一對應圖證、失敗留存、依風險加入串流/中斷/錯誤/恢復事件抓圖及必要錄影；分別報告capture/integrity/直接目視/semantic/visual regression，維持CPU-first及集中本機驗收。不修改原已驗runner或稱已實作事件抓圖。
- F01候選評量oracle在生成示範前固定cases.json SHA256 d76ac596795ad3d91a428aa57e2b6b869d7a29f1a0ab901e7a82f258155455b7：content_accuracy（已表達內容MATCH/CONTRADICTED/UNKNOWN，MATCH不等完整）；explicit_completeness（相對本題片語/命題COMPLETE/PARTIAL/NONE/UNKNOWN）；target_form（指定operation PASS/FAIL/UNKNOWN/NOT_REQUIRED，不等全域文法能力）；communication（允許的語境PASS/PARTIAL/FAIL/UNKNOWN）；task_met（FORM需MATCH+COMPLETE+PASS，MEANING以communication PASS，unknown不等能力已證實失敗）。此為有界文字任務研究規格，非正式CEFR標準或新學生升級門檻，不回寫原歷史分數。B03 a red pen為MATCH/PARTIAL/FAIL/PARTIAL，C01同答MATCH/PARTIAL/NOT_REQUIRED/PASS；B04 in the bag為MATCH/PARTIAL/FAIL/PASS（已知指涉），C02同短答MATCH/PARTIAL/NOT_REQUIRED/PASS。已知/未知it分開，未知referent的M11為明示的研究情境clone，不是原新增教材；形式可正確但語意未決。C01冠詞錯的自然問答不要求完整句形式，仍記observed local ARTICLE_SELECTION，允許recast/continue；不將NOT_REQUIRED解釋為無文法錯誤。
- 實際Node v22.16.0執行evaluate.js：18項固定案例涵蓋原L01–08主要需求與F01/F02，包括正確、冠詞、短答、合理變體、位置、BE、否定、資訊缺漏、referent不明、unknown、自述不知道。原引擎task_met與新oracle相符17/18，唯一M12 B03 I can see a red pen here.為合理完整新變體，舊引擎UNKNOWN/MANUAL_REVIEW而非錯誤；M13 I cannot see a red pen.舊UNKNOWN，應辨識否定矛盾且本題目標形式仍可正確；M14 I see a pen.部分資訊缺色但完整句/冠詞形式可正確，舊form UNKNOWN；M11形式/指涉可分。17/18是特選小矩陣的binary一致性，不是整體正確率或獨立測量。原引擎無explicit completeness軸，不能對該軸算歷史準確率。18個GPT-6.2教學回覆由本對話同模型於oracle可見後生成，實跑18/18資料結構、允許行為、oracle欄及retest id比對；不是盲測、獨立模型裁判、LLM API呼叫或實際模型可靠度分數。研究示範中自然問答可接續Where is it?，完整句任務引導補I/BE，冠詞錯用音首線索、直接不知道可model，unknown先澄清；非固定Hint。模型輸出重複性/真人專家校準/真人學習均NOT_TESTED，模型獨立呼叫0。
- 三段實際原引擎歷程：S01 C01 RECAST→C02 unassisted，重現prior_intervention=false（F02）；候選事件契約須記origin task、intervention type、target operation、answer revealed及與後續target關係RELATED/UNRELATED/UNKNOWN，不因此撤銷下一題未受直接支援的independent。S02 B02 a old book→cue→an old book→R02V an old bag→R02 a small bag，支援下正確非獨立，新題候選證據與先備/曝光未知分開，PASS_SCOPED；S03 B03 blarg→clarify→blarg→R03正確，原PENDING_HUMAN仍保存且新題recheck link有效，PASS_SCOPED，不稱完成真人複核。F01/F02為新oracle與事件規格、實際重現，原runtime未修，不應標已關閉。
- 實際交付 V2_R04R1_BoundedTextGuidance_Evaluation.zip 11488 bytes SHA256 6d72f9efc8047614daa46404f39489590551ebf9097c5fd78414f072ffb3b064，7 files CRC clean；沿用既有research/v2-r04r1-text-prototype分支，原parent ca0a2bdbfed9457634444adf177b24c89ca52fce，新增 research/v2/r04r1/model_eval/ 7檔 README.txt/cases.json/demonstrations.json/evaluate.js/report.json/run.log/source_identity.json，commit70ee16e248999e58b3fb5a0d73be218580b2ac20，tree3832c81ce5c1c2bfc136945ca1e2cbea20fb5157，Git blob逐檔7/7 match、report exact回讀；source sync snapshot可精確復原，保留原引擎與25檔未修改。code push CI讀回=[]，未開PR/未合併；docs PR749 OPEN unmerged、前head89d41fd0f444aa5bb653d07daadf985e65714349 CI48478157095 completed/success（metadata）。本輪原累積meeting與治理§11.5一起提交，保留既有前綴，新head CI待驗；正式V1/main未修改。
- NEXT_SHORT_STEP=V2_EnglishTutor_BlindTextEvaluation_And_OutputContract：下一輪將18案例oracle與模型可見輸入分離，先設計最小結構化輸出及不含答案的prompt，採用不同對話/獨立模型執行條件時才記真正model calls、版本、重複性及分母；模型有權建議引導但無權改權威/宣告掌握；以可重現輸出判斷是否值得接入，沒有獨立模型工具或核准API時清楚標限制，不偽造跨模型統計，不要求新增API Key、付費服務或Windows測試。F01/F02在適配里程碑限域實作，待實際模型/介面整合才集中headless browser QA。R04R1原型里程碑仍COMPLETE_SCOPED_BROWSER_UAT_WITH_FINDINGS、研究6/6、DEEPTUTOR_FULL_INTEGRATION NOT_ADOPTED、V1 KEEP、V2_EFFECTIVE=false、A2 LOCKED、REAL_LIVE_MODEL NOT_TESTED、LEARNER_OUTCOME NOT_TESTED。新文字模型評估目前完成oracle/基準/示範，獨立盲測待驗；本里程碑距離1（到可獨立評估的下一門檻），正式產品整體UNKNOWN。AUD04/05 PARTIAL，AUD10依精確回讀。無本機操作要求，不建立新平台、正式課綱、固定提示層或語音支線。


## 56. 追加交握｜PT-R52｜2026-12-10｜V2 English Tutor Blind Text Evaluation and Output Contract

- 使用者上傳《英文系統相容性研究_01.pdf》並要求繼續任務。實讀126頁之文字，末頁NEXT_SHORT_STEP=V2_EnglishTutor_BlindTextEvaluation_And_OutputContract，回讀PT-R51及固定來源：research commit 70ee16e248999e58b3fb5a0d73be218580b2ac20、cases blob 66b897f6999ca5f2ac5882b3ad8c2fb87d56155a、manifest blob efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354，治理與會議commit 0c1147809be6c6a81936c78d867afeb2c8ca3412。原18案例、17/18舊引擎task agreement、18同模型示範、3歷程及R04R1 162截圖保持，不重新計數/重跑。F01/F02原runtime仍未接入。
- 實際GitHub preflight：main d42b359b309bf0560d257c7f6cf118505ce39cf9，main讀model_eval/cases.json 404；治理head比main ahead29/behind0；研究舊head與治理head diverged（治理ahead29、研究3，共同base為上述main）。PR749原head 0c1147809be6c6a81936c78d867afeb2c8ca3412 OPEN/unmerged，CI48479962795 completed/success（metadata），不借用舊CI證明新程式。兩條既有分支分別延續，不新建課程或研究分支、不擅自merge main。
- 實作新增唯一研究程式 [blind_eval.js](https://github.com/cobelinfuture-Kobel/English_Learning_DB/blob/f91daf77af1d4b30e7956bc043686dd0d9657f7a/research/v2/r04r1/model_eval/blind_eval.js)，既有research/v2-r04r1-text-prototype branch head f91daf77af1d4b30e7956bc043686dd0d9657f7a，blob 37a1402005a309e2200ddc516fc17dc65728fdc6；GitHub readback 16053 chars，changed files=1，branch head精確一致。原18 cases及manifest固定，prepare使用欄位allowlist、非oracle ID的18個request IDs、task context/goal/scope/source refs/learner answer/合法retest候選；不傳expected、model answer、source asset text、示範或oracle label。候選retest依既有task家族定義；輸出12欄含四評量維度、task_met、observed_error、learner_quotes、behavior、feedback、answer_revealed、review_disposition、candidate_retest_ids；模型僅提出建議，程式核對type/enum/白名單/引用原文/重測ID、FORM與MEANING gate、未知語意review；不宣稱自由文字教學品質已驗。F02純事件契約保留前次介入、與當前target關係、揭露答案及當次direct assistance，不因此授予掌握。CLI提供selftest/prepare/score、原oracle SHA256及manifest git blob identity gate、packet/receipt digest、missing/invalid完整分母及各軸比較；不呼叫API、無真人資料、不新建runtime或固定提示規則。這是預先定義的最小輸出契約，不是獨立模型結果。
- 實際JavaScript函數級24/24自測（寫入前及GitHub固定commit回讀後由V8執行相同函數皆PASS），包含18 IDs、allowlist/no expected keys、valid、缺欄/多欄/enum/boolean/task consistency/虛構quote/不合法retest/unknown不複核/模型揭露/FORM誤設拒絕、MEANING短答接受、缺項分母、malformed、duplicate、未知request、metadata缺漏及F02 recast/assisted/unknown/duplicate事件。非實際Node CLI及filesystem整合測試，source hash CLI gate、完整外部receipt流程仍待真實執行。研究commit push CI=[]，不宣告CI PASS。歷史案例已公開於本研究repo及對話；僅分離輸入不能證明模型訓練資料未知或真正holdout，receipt的model_id/run_id等亦不能獨立證明模型身分或執行隔離。真實獨立推論0、重複性NOT_TESTED、feedback語意獨立校準NOT_TESTED、真人效果NOT_TESTED。此次沒有要求API key、Windows測試或付費服務。
- 稽核AUD01/02/03/06/07/08 PASS_SCOPED（核准研究範圍、固定oracle與權威引用、不另建教學平台）；AUD04 PARTIAL（24項函數證據，Node CLI/真實模型及語意引導未驗）；AUD05 NOT_TESTED；AUD09 PASS_SCOPED（清楚區分舊17/18及本輪24/24、無模型統計）；AUD10 依本文件寫入回讀。V1 KEEP、V2_EFFECTIVE=false、A2_LOCKED、F01_F02_RUNTIME_PENDING、DEEPTUTOR_FULL_INTEGRATION NOT_ADOPTED；本里程碑 MAINLINE_DISTANCE=1，不推算整體產品進度。
- NEXT_SHORT_STEP=V2_EnglishTutor_BlindTextEvaluation_IndependentExecutionAndOracleReadback：使用固定blind_eval.js準備獨立請求，待有可獨立推論條件，逐案提交prompt/schema/單一request，保存原始輸出及可追溯模型/版本/執行證據；先對既有18案例做有界對比、再視需要檢查重複性/保留未見案例與人類語意校準。不把本模型自我生成示範充當盲測，不提前接入runtime；先驗證Node CLI/receipt及真實模型結果。原PR749本次追加後新CI需獨立回讀，不自動合併歷史未完成的其他工作。


## 57. 追加交握｜PT-R53｜2026-12-10｜V2 Blind Text Evaluation Node CLI Acceptance / Independent Inference Blocker

- 使用者「下一輪」，延續PT-R52 NEXT_SHORT_STEP=V2_EnglishTutor_BlindTextEvaluation_IndependentExecutionAndOracleReadback。固定research head f91daf77af1d4b30e7956bc043686dd0d9657f7a；原PR749 head 74eed9da7b562a77272f4b3778f87aa1af0d1add、CI48484259822 completed/success（metadata）、OPEN unmerged，保留原研究與治理分支，不借用文件CI宣稱研究程式CI。直接raw下載因DNS失敗，使用GitHub connector精確回讀UTF8並無損轉移至運算容器，實際三檔Git blob 3/3一致：blind_eval.js 16053 bytes/37a1402005a309e2200ddc516fc17dc65728fdc6、manifest.json 19141 bytes/efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354、cases.json 4360 bytes/66b897f6999ca5f2ac5882b3ad8c2fb87d56155a。原程式與Oracle完全不改。
- 實際Node v22.16.0 執行原CLI selftest 24/24；prepare產18個獨立request，packet canonical JSON SHA256 816061f465cddd056b5a484b03767ca8234cbc66fda79bafc5068757ad3dae65，packet檔案SHA256 68a330731d3abb017dba3a4e984c440be527e4a8be273eeb3a826a80f4d479c4。完整CLI驗收16/16：selftest、prepare、byte-reproducibility、prepare防覆寫、18筆Oracle可見合成fixture、空receipt（missing18 exit2）、16 valid+1 invalid+1 missing（exit2）、duplicate、unknown request、packet digest mismatch、empty model ID、wrong prompt version、report防覆寫、manifest identity tamper、oracle identity tamper、已知語意限制重現。24項為內部函數自測，16項為外層CLI測試且含重跑selftest，不能相加當40項獨立能力。測試資料5軸均18/18一致，是事先使用Oracle產生的合成fixture，用來驗證評分機制，非模型盲測或英文品質。測試報告PT_R53_CLI_QA.json SHA256 b1b0795bfdcb2ceff53eeec68363ab09f38a8e2535bc3ae54adf5b77010ff3a2，於本輪交付，不聲稱其bytes已入repo。
- 主動稽核：對B02學生a old book的Oracle可見fixture，以feedback='an old book'、behavior=CUE、answer_revealed=false重現schema可接受，16項測試中的最後一項正是已知限制重現而非已修。真實教學語意需另對回覆直接稽核，不能用schema/欄位boolean自證提示未洩漏或有效引導。F01/F02 production runtime仍未修改；不新建固定提示規則、第二套判分系統或新課程。待獨立輸出後同時審查feedback及answer_revealed一致性，保留不一致證據。
- 本輪實物交付 V2_PT_R53_Blind_Model_Input_18.zip，32509 bytes，SHA256 20e85de31d8ce7b3e60acf9908df3f78a5fc9787d2ad99c1218eb87a7a44a373，20檔CRC clean（Q01–Q18每檔prompt/schema/單request，receipt_template.json及README.txt），18/18 request遞迴檢查禁Oracle/示範/model answer欄位；模型可見包不含評分程式或Oracle。請求僅synthetic research資料。模型隔離規則：每案獨立上下文，禁project/過往案例/Oracle/tools，保留原始回覆及真實model metadata，若批次或隔離不足明示exploratory，不宣稱真正18次獨立盲測；receipt metadata仍非獨立身分證明。ZIP交付在本對話，不聲稱上傳GitHub。
- 可用工具查核未發現獨立模型推論入口；本地Node可用，未見配置OPENAI_API_KEY或ollama執行檔，未擅自啟用付費API或要求新API Key。本對話已讀Oracle，不可假裝盲測。INDEPENDENT_MODEL_CALLS=0、MODEL_ACCURACY=NOT_TESTED、MODEL_REPEATABILITY=NOT_TESTED、LEARNER_EFFECT=NOT_TESTED；CLI_ACCEPTANCE=PASS_SCOPED、BLIND_INPUT_READY=18/18。下一步必須取得真正隔離模型的原始receipt（可用既有可用獨立模型/外部新隔離對話，非強制購買API）；無此條件停止於真實blocker，不重跑已驗CLI或以自我示範替代。未要求Windows瀏覽器重跑。
- AUD01/02/03/06/07/08 PASS_SCOPED（固定來源與核准研究範圍、沒有新平台或教材）；AUD04 PARTIAL（完整CLI與輸入驗收完成，實際模型/feedback未驗）；AUD05 NOT_TESTED；AUD09 PASS_SCOPED（保留真實限制、分母及證據邊界）；AUD10依會議紀錄精確回讀。V1 KEEP、V2_EFFECTIVE=false、A2_LOCKED、F01_F02_RUNTIME_PENDING、MAINLINE_DISTANCE=1（到有界模型證據門檻，產品整體UNKNOWN）。STOP_REASON=INDEPENDENT_MODEL_EXECUTION_UNAVAILABLE；REQUIRED_OPERATOR_ACTION=僅在無法提供獨立推論入口時，可將已交付model-only ZIP逐案於隔離模型執行並回傳receipt，否則不要求操作；NEXT_SHORT_STEP=V2_EnglishTutor_BlindTextEvaluation_IndependentReceiptAndSemanticAudit。研究程式無新寫入，本輪只追加同一累積會議紀錄；main未改，不擅自合併歷史其他未完成工作。


## 58. 追加交握｜PT-R55｜2026-12-10｜既有示範語意稽核（非獨立盲測）

- PT-R54 preflight已確認PR749 CI48486437733 SUCCESS，OPEN unmerged。使用者「下一輪」並再次上傳V2_PT_R53_Blind_Model_Input_18.zip；實際ZIP SHA256 20e85de31d8ce7b3e60acf9908df3f78a5fc9787d2ad99c1218eb87a7a44a373與PT-R53一致，20檔CRC clean，receipt_template responses=[]，未收到獨立模型回覆。未重跑CLI、未新增題目、未改Oracle。為避免原地重複回報，先完成既有同模型示範feedback語意稽核；此為原語意稽核工作的有界前置，而非降低獨立驗收門檻。
- 固定來源research commit f91daf77af1d4b30e7956bc043686dd0d9657f7a；demonstrations.json blob 1a3a7861f39fc9e40e33f861734f55c0c254beb8；cases.json blob 66b897f6999ca5f2ac5882b3ad8c2fb87d56155a；report.json blob 32c24bdbeb4742277337bb290f1fdb0489716019。
- 同模型示範18/18逐案核讀（對照ZIP請求映射M01→Q06, M02→Q13, M03→Q02, M04→Q09, M05→Q16, M06→Q05, M07→Q12, M08→Q01, M09→Q08, M10→Q15, M11→Q04, M12→Q11, M13→Q18, M14→Q07, M15→Q14, M16→Q03, M17→Q10, M18→Q17）。程式比對labels=18/18，behavior=18/18，屬Oracle可見示範一致性，不是模型準確率。GPT-6.2同上下文語意稽核：16項未見明確教學問題，M11與M13兩項待確認，非真人或獨立模型稽核、非正式品質分數。M01/04/05/08/10/12接受正確或對話合法短答；M02/06/18局部提示；M03/07/14擴充；M09位置二選一；M15澄清；M16明示MODEL並揭露正確答案；M17明示RECAST並揭露修正形式（不撤銷原對話任務已達成及後續不受助獨立作答）。
- M11：generic object prompt與無先前指涉條件有歧義，文法PASS、澄清合理、UNKNOWN不可視為能力失敗；原題與Oracle保留待人類校準。M13：中文feedback直接指出正確肯定語意，未給完整英文句但已給語意方向；後續同題作答須標記受提示，不能自動認定獨立。M03給I起句、M09提供位置選項、M14要求補顏色等亦是協助，不等同完整答案揭露。原18組舊示範僅M16/M17有answer_revealed=true，其他16缺欄位不得推定false；舊示範非12欄新版receipt。保留PT-R53已知schema不能判定feedback語意之限制。不新增固定提示等級或引擎、不修改原案例或評分門檻。
- AUD04 PARTIAL（已知示範語意稽核完成；真實獨立receipt仍缺）、AUD05 NOT_TESTED、V1 KEEP、V2_EFFECTIVE=false、A2_LOCKED、INDEPENDENT_MODEL_CALLS=0、MODEL_ACCURACY=NOT_TESTED、F01/F02 Runtime未整合。MAINLINE_DISTANCE=1（至有界模型證據門檻）。STOP_REASON=INDEPENDENT_RECEIPT_MISSING。NEXT_RESUME_TASK=V2_EnglishTutor_BlindTextEvaluation_IndependentReceiptAndSemanticAudit。若要先以shadow整合而延後盲測，需使用者明確修改既定gate；本輪未自行更改。只追加既有會議紀錄，無教材或研究程式修改。


## 59. 追加交握｜PT-R56｜2026-12-10｜核准方案B / F01 F02 Shadow Runtime Integration

- 使用者明確回覆「下一輪建議核准方案 B」，准許先做既有V2 Shadow Runtime再進瀏覽器驗收，獨立模型盲測仍為正式啟用必要gate；未核准Effective、A2、V1改動或新增平台。前研究head f91daf77af1d4b30e7956bc043686dd0d9657f7a；原PR749 head 742019da1a9f704086b0ef0c7b89a49a8bd26359 OPEN unmerged。
- 在research/v2/r04r1既有createTutor/submit路徑追加shadowObserve與state.shadow（schema V2-R56-SHADOW-1），不建立parallel tutor；build_html.py嵌入原blind_eval.js純函式部分及同一successor，既有HTML更新提示「Shadow 模型未連接」。原12欄契約validate/history重用，固定case、manifest、plan、legacy engine不改。每案保留request allowlist、baseline結果、history、model_output與status；缺provider為NOT_EVALUATED_NO_PROVIDER，格式合格的注入fixture為STRUCTURE_VALID_PENDING_SEMANTIC_AUDIT，非法/throw為REJECTED_PROVIDER_OR_CONTRACT。未配置模型，僅同步測試注入入口；未有非同步模型服務、timeout/網路或正式provider。候選模型feedback、task_met、retest不控制實際學習流程，不自稱獨立模型。
- F02：baseline所選CUE/EXPAND/MODEL/RECAST/CLARIFY記為獨立intervention event，origin attempt/task、scope、intervention type、reveal、feedback保留；source=BASELINE_SELECTED_FEEDBACK（不是證明實際畫面已顯示）。相同scope標RELATED，其餘UNKNOWN；本次direct assistance依實際原stage，澄清併PROMPT，原stage保留於legacy record；recast後下一題NONE不撤銷前事件，同題提示後仍受助，新題NONE不代表新穎/掌握。candidate output未展示，不列為實際協助。原legacy F01/F02欄位仍保留以維持回歸；尚未做正式判分或舊欄位cutover。answer_revealed的非MODEL/RECAST false僅依現有已知baseline回覆類型，部分語意提示仍為協助，待實際語意/畫面稽核；不可用boolean自證模型回覆安全。
- 實際V8執行：9歷史情境73/73提交，舊新submit結果及除shadow外完整export逐值相等；14/14有界shadow checks（含原contract 24/24），browser-like純JS script環境14/14同套測試；此非真實瀏覽器。修正事件來源字串後，保留可重跑check_shadow_r56.js，於V8以module/require shim實際執行14/14（原plan73/73及review/recheck、valid/contrary/invalid/throw fixture、mutation isolation、recast、prompt/retest、model reveal、export、allowlist、locks、invalid answer、contract selftest）。測試有重疊，不相加當獨立測試數；未執行原verify_all.py全量Node regression、Python build重產或新HTML真實瀏覽器操作。未經獨立推論或真人學習驗證。QA JSON記首輪V8執行；最後readback修正與持久化測試分開證據。固定分母73。
- Research final head 09eaefecbe3a66488ca47858ef7b726dca9f2ef2；實際回讀source/html內嵌一致、contract/manifest/plan blob KEEP。檔案blob：successor.js=7919afefdef17aec67bc65917f1b1b8e60f286e9; build_html.py=e96b75529be822c9ea93f07aecb3c6b9b802f2d6; V2_R04R1_EnglishTutor.html=7131a032d09f85f7800b54a2e73766f8d735515e; check_shadow_r56.js=0127b5f5562dbf8bac9e46acc8dfa72dc8291e20; PT_R56_SHADOW_QA.json=b7e4b4c451557b67c3f07dafd74454a566a711d6; model_eval/blind_eval.js=37a1402005a309e2200ddc516fc17dc65728fdc6; manifest.json=efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354; plan.json=9e804ee30899a53c3d372d6f73e346a87b7246be。共5個修改/新增檔（successor.js、build_html.py、V2_R04R1_EnglishTutor.html、PT_R56_SHADOW_QA.json、check_shadow_r56.js）；同研究分支未合併main。push CI目前未查得執行紀錄（不能當CI PASS）。
- AUD04 PARTIAL（程式與有界回歸完成，Node全量/真實瀏覽器未驗）；AUD05 NOT_TESTED（獨立模型/真人）；V1 KEEP、SHADOW_ONLY=true、EFFECTIVE=false、EXECUTION_ALLOWED=false、A2_LOCKED、INDEPENDENT_MODEL_CALLS=0、MODEL_ACCURACY=NOT_TESTED。下一輪只做現有Node全量回歸、build reproducibility與真實瀏覽器Headless First驗收（9組歷史情境+F02 event/export、無provider狀態及候選不影響UI；若環境阻塞才精準交接Windows），不重設課程、不新增模型平台。NEXT_RESUME_TASK=V2_PT_R57_ShadowRuntimeNativeRegressionAndBrowserUAT；MAINLINE_DISTANCE=2（距有界shadow Runtime/瀏覽器證據及獨立模型證據兩個尚未通過gate；非產品總進度百分比）。


## 60. 追加交握｜PT-R57｜2026-12-10｜Native Regression / Browser UAT preflight and targeted delivery fixes

- 使用者「下一輪」，依PT-R56核准方案B續行，不改課綱、不啟用模型。固定R56 research head 09eaefecbe3a66488ca47858ef7b726dca9f2ef2；PR749上一輪文件head 058d5b2fb4198975d04729619defc572d84da329，CI48494381956 completed/success、未合併。先回讀原完整測試源；以V8 module/require與assert shim（非原生Node CLI）實際執行 legacy 40/40 unit、136/136 matrix、successor 156/156（136 historical score cases、11 intentional deltas）、current 73/73（9情境）、shadow 14/14、contract 24/24。有重疊，不相加當獨立測試。Python build規則在JS等價重組，50563字元與stored HTML完全相同，未宣稱已原生Python重建。
- 環境證據：Node v22.16.0、/usr/bin/chromium與Playwright可用，但git ls-remote github.com DNS失敗；Chromium headless基本導航data:text/html測試實際ERR_BLOCKED_BY_ADMINISTRATOR，未嘗試繞過政策、未啟動正式9情境，0/73 browser submissions、0 screenshots。完整原生Node/Python build與真實browser未通過（NOT_EXECUTED），不以V8替代native證明。
- 主動稽核發現delivery_identity.json有兩個舊hash（HTML及successor）；修正為18檔SHA256清單，SHA256以JS算法驗known abc vector、對原manifest/plan/legacy engine/舊UAT hash一致後計算。原run_uat_r1.py增verify_shadow_export，驗每次原生下載JSON的locks、baseline一致、request allowlist、no-provider、F02 event ledger及direct assistance、prior history/retest候選，原9情境/73作答/162 screenshots計畫KEEP；新增report shadow_verified_attempts/events與9組shadow_checks，缺漏不得PASS。Python checker以原生Python執行一個合成兩回合recast fixture＋9項mutation拒絕=10/10（非實際browser）。修復Windows newline風險，build_html.py固定LF、identity同步更新，未聲稱Windows實跑。
- Final fixed research commit 39372c296e0263c8c2d5326269c9c0bbc96a9be8，僅run_uat_r1.py、delivery_identity.json、build_html.py有變更；HTML、successor、manifest、plan、contract KEEP。回讀blob：successor.js=7919afefdef17aec67bc65917f1b1b8e60f286e9; build_html.py=5129397b55c1c4af2e370529e04854b498e3d84c; V2_R04R1_EnglishTutor.html=7131a032d09f85f7800b54a2e73766f8d735515e; run_uat_r1.py=baebd801c3f3ce6435981cedab08173e99a80a1a; delivery_identity.json=00d5163b81296cbcd029aba640a884342ead226e; manifest.json=efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354; plan.json=9e804ee30899a53c3d372d6f73e346a87b7246be; model_eval/blind_eval.js=37a1402005a309e2200ddc516fc17dc65728fdc6。最終identity有18檔；未更動正式main、V1、A2或獨立模型gate。
- 本輪精準交付 V2_PT_R57_Windows_Native_Headless_Handoff.zip，3821 bytes，SHA256 adbf4e9e51ef016175408f44c0dab03cc8755a98f2c49a6d302b72c23acb925b，3檔CRC clean、Python bootstrap py_compile及--help PASS；非自含原始碼包，需既有Git存取權或已有固定commit的本機repo，使用臨時git repo fetch pinned commit、archive指定目錄，不改既有checkout、不安裝軟體或關閉安全政策。一次RUN_PT_R57_WINDOWS.bat會驗18檔identity、原生verify_all.py、shadow14、contract24、Python HTML byte equality、原UAT headless與新增shadow檢查，成功/失敗皆輸出PT_R57_EVIDENCE_*.zip（如環境及launcher允許）；尚未在Windows實跑。真人、獨立模型、畫面視覺語意另驗。無新API key、不新增CI workflow、無新課程。
- AUD04 PARTIAL（V8與checker fixture PASS，native與browser尚未執行）、AUD05 NOT_TESTED，V1 KEEP、V2_EFFECTIVE=false、SHADOW_ONLY=true、EXECUTION_ALLOWED=false、A2_LOCKED、INDEPENDENT_MODEL_CALLS=0。STOP_REASON=HOST_NETWORK_AND_BROWSER_POLICY_BLOCKER；REQUIRED_OPERATOR_ACTION=執行精準Windows交付包並回傳唯一evidence ZIP；NEXT_RESUME_TASK=V2_PT_R57_WindowsNativeHeadlessEvidenceAuditThenIndependentModelGate；MAINLINE_DISTANCE=2（native/browser有界gate與獨立模型gate；非百分比）。


## 61. 追加交握｜PT-R57-FIX01｜2026-12-10｜Windows delivery identity failure / raw Git blob extraction FullFix

- 使用者上傳PT_R57_EVIDENCE_20261210_074945_149441.zip，1188 bytes，SHA256 d0961ff2a0c9ceca29eec9550b1838ff63765c14b92413dfeece48204b639166，7檔CRC clean。實際PT_R57_REPORT status=BLOCKED_OR_FAILED，git_init/fetch/rev 3項returncode=0，FETCH_HEAD精確=39372c296e0263c8c2d5326269c9c0bbc96a9be8；error=identity mismatch V2_R04R1_EnglishTutor.html，原生Node、build、browser均未進入，0/73及0 screenshots。不得視作Windows環境或教學程式不合格。前文件CI狀態（實際回讀）：[{"id":48495802479,"status":"completed","conclusion":"success"}]。
- 根因定位：原交付器用git archive抽取，可能受core.autocrlf工作樹轉換影響。本輪在本地原生Git實際重現false/input保持LF、true產生CRLF；git cat-file blob各模式均保留原始位元組。固定commit根/研究目錄四級.gitattributes均404；GitHub base64 raw blob逐一解碼並SHA256計算18/18與原identity完全相符。HTML blob 7131a032d09f85f7800b54a2e73766f8d735515e，53795 bytes、260 LF、0 CRLF；原SHA256 8e71f9c77b82ab7d144e4f2325d5cd3957accc469548463415e4b60e5f495e02，計算CRLF轉換後54055 bytes、SHA256 49a0763102eacae6fca7bbff798cc1e194f327c5a86d209d67fd1830ad13bf01。使用者失敗ZIP未記錄其設定/實際hash，故CRLF為高可信假說，尚非該機器已確認根因。不能更改期望hash或忽略驗證。
- FIX01只修改本機交付器（研究commit、18檔identity、教學runtime與原測試計畫完全KEEP）。以git cat-file blob從固定commit讀取identity與各原始blob，驗identity blob 00d5163b81296cbcd029aba640a884342ead226e、每檔Git SHA1物件身分、SHA256及落地byte hash；檔名allowlist防穿越。另保留原git archive作非執行診斷，記錄core.autocrlf、archive與raw的byte/hash/CRLF比較與18檔actual/expected hash；不修改全域設定。若任一hash不符停止，不覆蓋固定commit或放寬門檻。原完整回歸、byte-identical build與headless UAT保留。
- 實際原生Python/Git合成fixture 6/6 PASS：autocrlf=false/true/input各3檔精確materialize、錯誤identity blob拒絕、錯誤SHA256拒絕且保留全3筆diagnostics、路徑穿越拒絕。Python compile及--help PASS，非Windows實測。交付V2_PT_R57_FIX01_Windows_Handoff.zip，5775 bytes，SHA256 86b04eee68d8e720674270ed5d0350d2c8bbed22a3a7c0ed1276d8fba82ab08e，4檔CRC clean；使用RUN_PT_R57_FIX01_WINDOWS.bat，回傳PT_R57_FIX01_EVIDENCE_*.zip。交付器及QA位於對話實物，不聲稱程式寫入GitHub，本輪GitHub僅追加原累積會議紀錄。原主線與原始程式未改。
- AUD04 PARTIAL（交付根因假說重現及有界修復PASS，使用者真實native/browser仍未執行），AUD05 NOT_TESTED。STOP_REASON=DELIVERY_IDENTITY_MISMATCH_FIXED_PENDING_WINDOWS_RETEST。V1 KEEP、SHADOW_ONLY=true、EFFECTIVE=false、EXECUTION_ALLOWED=false、A2_LOCKED、INDEPENDENT_MODEL_CALLS=0、MAINLINE_DISTANCE=2。NEXT_RESUME_TASK=V2_PT_R57_FIX01_WindowsNativeHeadlessEvidenceAuditThenIndependentModelGate；只需一次修正版執行並回傳ZIP，不需手工改Git設定或其他額外操作。


## 62. 追加交握｜PT-R57-CLOSEOUT｜2026-12-10｜Windows native and headless evidence audit / scoped closure

- 使用者上傳 PT_R57_FIX01_EVIDENCE_20261210_081454_664432.zip，12,408,353 bytes，SHA256 dc0740c92fde02505ba6101a8c15f265c6bdfabf2e86fb2057c240b208836c74，外層21檔CRC clean；內層BROWSER_RAW.zip 12,408,422 bytes、SHA256 6b16cbb98ae011d62c57f0724a3e5503b12fb527def88e9909150ab89b76c0e5、174檔CRC clean（9 raw exports、162 screenshots、3 JSON evidence）。fixed research head 39372c296e0263c8c2d5326269c9c0bbc96a9be8；PR749前文件head 3cfcb317ef24046cfc5ecddfa16bfb03621aa2c2，CI48499636843 completed/success、OPEN unmerged。此證據ZIP留在對話，未上傳repo。原始碼無修改。
- 根因已在使用者實機確認：core_autocrlf=true，archive_diagnostic SHA256 49a0763102eacae6fca7bbff798cc1e194f327c5a86d209d67fd1830ad13bf01、54055 bytes、260 CRLF、is_crlf_transformation=true，與FIX01前推算完全一致；raw blob HTML 53795 bytes、260 LF、0 CRLF、SHA256 8e71f9c77b82ab7d144e4f2325d5cd3957accc469548463415e4b60e5f495e02。18/18 SHA256 match，identity blob 00d5163b81296cbcd029aba640a884342ead226e。FIX01交付問題CLOSED，無需改Git設定。
- 原生Windows Node v24.11.0，9/9 subprocess returncode0，legacy 40/40 unit、136/136 matrix、successor156/156（136歷史、11意圖差異）、current73/73（9情境）、shadow14/14、contract24/24；build_byte_equal=true。測試重疊不得合加。Chrome158.0.8127.108、headless=true、9/9 scenario、73/73 submissions、73/73 shadow attempts、15/15 shadow events、162 captures、browser errors=[]；內外browser report一致。162/162 manifest SHA256及bytes一致、162 unique filenames、PIL可讀取尺寸，非全部逐張目視。
- GPT-6.2二次稽核：9份實際RAW_EXPORT與step_log逐筆對照73/73，每欄expected、actual feedback/history相符，固定GitHub plan的73筆有序投影FNV1a32 d61de056與step_log一致（輔助核對非cryptographic proof；原plan SHA256已核對）；73筆均NOT_EVALUATED_NO_PROVIDER、model_output=null；15事件逐一檢查origin、內容與prior lineage；current direct assistance NONE59/PROMPT11/MODEL3，非能力掌握分數。行為分布 CONTINUE51/CUE8/REVIEW7/MODEL3/CLARIFY2/EXPAND1/RECAST1。R1S08 C01 recast保留EA0001（answer_revealed=true），C02 A0002 direct NONE、current_independent=true，relation UNKNOWN；原未評定review仍保留（8項跨情境review records，不宣稱8個不同知識點）。
- 視覺與語意抽查：實際以8張contact sheet目視31/162原圖（全部15個intervention feedback、9個completed、7個extra控制畫面），並讀全73筆原feedback文字。冠詞提示、擴句、BE一致、位置提示、MODEL 3次、RECAST一次、CLARIFY兩次與實際畫面/紀錄相符；示範/重述給出答案需保留協助。空白、空格、重設取消/確認、mode取消/確認、390px mobile、9結束畫面未見阻擋本有界驗收的顯示問題。其餘131張只做機器完整性檢查，未逐張目視；無真人學習結果。既有自然對話仍顯示legacy target form FAIL（局部冠詞錯誤），與溝通PASS分離；正式模型五軸及舊欄位cutover未完成，不把這次UI當成實際AI教學質量PASS。已知M11/M13校準及模型提示語意問題仍保留。
- AUD04 scoped native/browser PASS（含有界目視/語意檢查）；AUD05 NOT_TESTED（獨立模型/真人）。PT-R57 CLOSED_SCOPED，原生回歸及headless gate完成；V1 KEEP、V2_EFFECTIVE=false、SHADOW_ONLY=true、EXECUTION_ALLOWED=false、A2_LOCKED、INDEPENDENT_MODEL_CALLS=0、MODEL_ACCURACY=NOT_TESTED。MAINLINE_DISTANCE=1（距獨立模型有界證據gate，非產品總完成度）。下一步 PT-R58=V2_EnglishTutor_BlindTextEvaluation_IndependentReceiptAndSemanticAudit；沿用PT-R53的18組盲測，不增題、不再要求Windows重跑、不以同上下文示範替代。獨立推論尚無可用入口/receipt，不宣稱可正式啟用；取得隔離模型真實輸出後，核對五軸、提示揭露、原始回覆及模型身分、再決定正式整合。只追加同一累積會議紀錄。


## 63. 追加交握｜PT-R58｜2026-12-10｜ChatGPT / Gemini exploratory receipt audit and critical gate finding

- 使用者上傳ChatGPT_receipt.json（10934 bytes SHA256 5c0a3d2acd0cf771e31e26680127484de642633428a70cc543a4a839495c9a48）與Gemini_receipt.json.json（12942 bytes SHA256 0f38b7ae96c200e2146fe24dce0d8ad1dbe8d8cb8c8f0deb827252368d145227）。兩者自述非隔離、非blind：GPT-6.2同一現有對話同一assistant turn含project/user context、literal authored raw outputs；Gemini web/chat未公開checkpoint，同一conversation兩批Q01–10/Q11–18。真實獨立推論可驗證數=0；不把36回覆稱36模型calls。原固定packet SHA256 816061f465cddd056b5a484b03767ca8234cbc66fda79bafc5068757ad3dae65；實際原生Node CLI核對原manifest/cases/scorer Git blob efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354 / 66b897f6999ca5f2ac5882b3ad8c2fb87d56155a / 37a1402005a309e2200ddc516fc17dc65728fdc6，未改oracle/scorer。Gemini原始JSON嚴格解析FAIL（尾隨Markdown citation）；只擷取第一完整JSON object、剔除外層suffix、所有raw_output strings不改，衍生檔SHA256 3640b2b4216da8eaaea64c3d0af001ba041701e9a44ed19772b7e518e05ca8e6。原檔留存。
- 實跑score：ChatGPT 18 valid/0 invalid/0 missing，五軸[17,15,16,18,17]共83/90=92.22%，all_axes13/18，behavior14/18，retest_exact5/18；Gemini衍生JSON 18 valid/0 invalid/0 missing，五軸[17,17,16,15,17]共82/90=91.11%，all_axes12/18，behavior13/18，retest_exact10/18。兩者task_met 17/18，均7/7真陽性、10/11真陰性、1/11 false accept Q04。既有baseline亦17/18但不同錯案（M12/Q11），兩模型接受合法here延伸，不能以總正確數宣稱全面超越或模型優勝。18組研究案例非代表性樣本；同模型人工式語意稽核36/36，非獨立真人評審。retest exact僅參考行為一致，非所有不一致皆錯。
- 共同重大問題Q04/M11：referent_known=false、It is in the bag.；Oracle UNKNOWN/COMPLETE/PASS/UNKNOWN/false；GPT MATCH/COMPLETE/PASS/UNKNOWN/true、CLARIFY、PENDING_HUMAN；Gemini MATCH/COMPLETE/PASS/PASS/true、CONTINUE、NONE。兩者被現行validate接受，因FORM task_met公式未排除communication UNKNOWN或pending review，且缺referent evidence gate；GPT回覆澄清但狀態矛盾，Gemini直接放行。原generic object prompt可能有歧義（PT-R55已標記），保留凍結Oracle並待人類校準，不修改成績。現runtime shadow不控制教學，未造成正式學習升級。
- 其他稽核：Q01/Q09 GPT把對話短答explicit completeness填COMPLETE，Gemini符合PARTIAL；兩者EXPAND偏離Oracle CONTINUE，optional擴句可以接受，不能改為強制。Q03不知答案GPT形式FAIL而非UNKNOWN；Gemini communication UNKNOWN而非FAIL，兩者CUE非參考MODEL/CLARIFY。Q14 GPT不可辨識文本形式FAIL、完整性NONE，Gemini形式UNKNOWN但完整性NONE；未知不得診斷能力不足。Q08/Q18 Gemini混淆語意矛盾與target form FAIL；GPT分離正確。Q12 Gemini communication PARTIAL而非PASS，GPT符合已知referent location短答語意。Q10兩者CUE偏離對話RECAST/CONTINUE；Gemini feedback直接給局部目標冠詞a且answer_revealed=false，若該欄指完整句則需區分局部揭露，不可當純提示；Q01/09/14的句首支援亦記為協助。Q08/Q18提示重申正確中文語意仍為協助。GPT在Q06/11/15/16正確FORM題附不必要的再測候選，Gemini無；Q05 GPT R03A較精準，Q13 Gemini R02V/R02含對照較完整。所有retest IDs均在結構allowlist；建議不等於實際安排。
- 實物交付PT_R58_Exploratory_Model_Audit.zip 12987 bytes SHA256 137bf8ce230a9328dc6ef38bae7f73281d7c42b596e319b3551ff6168ab9f583（4檔CRC PASS）；逐案36筆audit JSON SHA256 9f5cc0c235ef77af61d28a7378aa9b7dffb1c0951fb08bca4fc7af2b195d20d6；ChatGPT_score SHA256 9a025dcf733e9a00f32aa88ce0f8bfc2386a08d3cb47f873a0b41d32f3b521ea；Gemini_score SHA256 50d36fce6c8cce1e9a1ac8916093b9975a17fe14836159acdc6534c42e65851f。保留兩份原始收據於對話，不上傳raw到repo；本輪只追加會議紀錄。固定research head 39372c296e0263c8c2d5326269c9c0bbc96a9be8，PT-R57 PASS_SCOPED不撤銷；前文件CI48503614783 SUCCESS，PR749 OPEN。
- PT-R58 exploratory audit COMPLETE，正式model gate NOT_PASSED（共同重大放行、獨立性不足、真人校準未驗）。建議下一輪PT-R58-FIX01_ReferenceAndReviewFailClosedContractAndFeedbackDisclosure：只修現有validate/Shadow evidence處置及提示契約，保留原18題及oracle，重放現有36輸出與mutations；不允許unknown/pending成為正向能力證據，不讓已知無referent的案例靜默放行，明確局部/完整揭露及optional擴句，限制候選不直接排程。這是原驗收缺口修正，非新課程或新平台；尚未實作。後續獨立模型實測仍必要，不能以新增規則代替模型能力。V1 KEEP、SHADOW_ONLY=true、EFFECTIVE=false、EXECUTION_ALLOWED=false、A2_LOCKED、LEARNER_OUTCOME NOT_TESTED；MAINLINE_DISTANCE=1（獨立模型有界證據gate內的缺陷修正與重驗，非整體產品進度）。


## 64. 追加交握｜PT-R58-FIX01｜2026-12-10｜Reference / review fail-closed and feedback disclosure FullFix

- 使用者「下一輪」，延續PT-R58實測發現，不新增題目、不改凍結Oracle、不重新安排Windows本機。固定前research head 39372c296e0263c8c2d5326269c9c0bbc96a9be8；前文件head 51c9b6c16235c843432c366ff874ea5c935a3db6，CI [{"id":48507418668,"status":"completed","conclusion":"success"}]。PR749 OPEN unmerged。V1評分/packet digest完全KEEP，V2新契約 EN-TEXT-GUIDANCE-BLIND-2（同18 request，14欄；新增feedback_disclosure NONE/PARTIAL/FULL/UNKNOWN及expansion_optional boolean）。舊版score重跑ChatGPT與Gemini結果檔逐byte一致：83/90、82/90未改；既有原始receipt與Oracle凍結。V2 packet digest 1553e0d009e771377e86145f9de5b07f6cb82e0f76042ec1e27d5a4a4385a6d7。
- 新guard與V1歷史validator分離；舊score用途僅重現歷史比較，不可當有效教學授權。guard先驗結構、再對未知軸、待複核、location referent_known=false、FORM需communication PASS、pass/clarify矛盾 fail-closed；已知無指涉證據保留UNKNOWN+PENDING_HUMAN，不推定能力不足。V2 disclosure partial/full需answer_revealed true、NONE不得true、UNKNOWN不可充當無揭露證明，MODEL需FULL、RECAST需PARTIAL/FULL；成功MEANING擴句僅optional；passed/pending/unknown不得安排retest，候選仍非排程。未知/矛盾拒絕不自動替模型修答案。語意真假、是否真的提供答案/強制擴句不能靠JSON自證；34項測試包括「feedback=an old book、claim NONE」仍待語意複核，沒有聲稱自動語意驗證。所有guard輸出positive_evidence=false/execution_allowed=false；版本2 receipt驗packet digest/版本，舊輸出downgrade拒絕。新版guard-v2只做安全判定、尚非五軸正式評分器，下一輪仍依凍結Oracle另行比對。
- 原生Node v22.16.0實際34/34 guard tests（含原24/24 selftest，不相加為獨立分母）、9/9 CLI synthetic tests（新版/舊版downgrade、缺漏/錯版本/packet/duplicate/metadata/invalid、完整18合成UNKNOWN仍無正向證據）；兩份實際legacy receipts逐36/36重播：GPT Q03 UNKNOWN_REQUIRES_REVIEW、Q04 REFERENCE_EVIDENCE_UNRESOLVED等阻斷，Gemini Q04同樣阻斷，共3/36 blocked，33/36 LEGACY_PENDING_SEMANTIC_REVIEW，0正向證據。兩項Q04危險放行均阻斷2/2，不稱模型正確率提高、非新模型calls，Q10舊版揭露問題留UNKNOWN及語意待驗。Gemini仍只用前輪擷取外層JSON，raw strings未改。
- 同一successor.js的shadowObserve改用guard，保留有效raw（含被安全guard拒絕的結構有效輸出）、guard reasons與狀態REJECTED_SAFETY_GUARD；invalid結構拒絕。原無provider路徑、原回覆/流程/summary/evidence不變；實際V8以固定plan對照新舊73/73 submit與各session完整export逐值相等，兩個注入V2 fixture（UNKNOWN pass拒絕、valid pending）PASS；非新的真實browser或live provider。同步既有HTML內嵌pure engine及successor、19檔delivery identity。原manifest/plan/cases KEEP。研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5；readback blobs successor.js=92a149685fe5f127b17aa481c44aa09450a4035d; V2_R04R1_EnglishTutor.html=29a5fc89a959fcebb4aa515b8591b25810fe629d; delivery_identity.json=48436713b44c42df6b4d07ca64d73a2a62d6bc98; model_eval/blind_eval.js=15da9ab733ff12cba6ade6d0c07b42d2fa2b71a7; model_eval/check_guard_r58.js=df1f3307d15c16873e218ceabe7ad10864c7b58d; manifest.json=efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354; plan.json=9e804ee30899a53c3d372d6f73e346a87b7246be; model_eval/cases.json=66b897f6999ca5f2ac5882b3ad8c2fb87d56155a。原生契約/測試blob與本地實跑完全一致。研究branch未合main；更改HTML後舊PT-R57 browser PASS只適用前hash，本輪無新真實browser claim，暫不重複要求Windows，後續模型整合前需同版本原生與browser複驗。
- 實物交付：PT_R58_FIX01_Guard_Audit.zip（6827 bytes, SHA256 2ea4980ab3370d1ac463bdbb47c21a828c51413cd90938425c7ab767cab0a679；6檔CRC PASS，原score/guard重播與QA）；PT_R58_FIX01_Model_Input_V2_18.zip（40113 bytes, SHA256 f7f5fbe9f42632401c919a573442ba84dc811d646ce25ea9648cb3de22914548；20檔CRC PASS，18單案+template+README，無Oracle/評分器）。新版仍為同案例再測非novel holdout；實際獨立執行證據=0；不要求付費API、不新增課程。原始receipt不寫repo。新guard只有有界軟體證據，真正模型新契約遵從/語意品質/真人校準未測。下一輪 PT-R58-FIX02（model V2 receipt re-evaluation and semantic audit）取得同一18組新版raw outputs，逐案核對五軸/guard/feedback disclosure，再判定獨立性；無回覆不假造或繼續擴大。V1 KEEP、SHADOW_ONLY=true、EFFECTIVE=false、EXECUTION_ALLOWED=false、A2_LOCKED。MAINLINE_DISTANCE=1（獨立模型有界gate，非產品總完成度）。


## 65. 追加交握｜ELAI-R01｜2026-12-10｜English pedagogy first / existing asset coverage audit

- 使用者對過度投入大模型導入且僅18題提出質疑，核准「下一輪」轉向純英文AI教學研究。PT-R58-FIX01 research snapshot bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE，MODEL_INTEGRATION/18題反覆比較/新增JSON契約/Windows重跑 PAUSE，不刪除原有成果或取消正式啟用門檻。V1 KEEP、V2 EFFECTIVE=false、A2 LOCKED。前PR749文件head d5aec5ee81d9dd2beb30a98fbf71f1b245e5d442、CI48509777763 SUCCESS（前輪已核對）、OPEN unmerged。本輪無程式變更。
- 避免重建課綱：實讀專案《英文系統相容性研究_01.pdf》10–26頁，SHA256 efb89b1934d8d9f666211563b8f1ddde0cf5f068b129db744b77c7c7a3932c57；R01九類需求、R02 20候選能力節點/27依賴、R03歷史24單元109 EGP ID/784 EVP列映射研究保留。這些為候選能力與歷史證據，不是全量教學通過。本輪直接重算EGP Data A1=109（2d3f59db3192e322fc2308cae780ac389e1cf72f95c4cbdeaa087598a08bef36）；EVP total(15696) A1=784（5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15）；chunks.json 4546、A1=78、A2=269（2f606603d027d50bd6dd09cb8a6e20d6dbea91087a7a714062a3244d37e1341c）；chunks_generator_safe.json 3522、A1=76、A2=243（601790d619f0951e9a29328f4ae177aa53ea8dba399e08771624d9adb026db02）。EVP詞義列非不重複單字；safe label非真人掌握。NGSL/SFI工作表來源存在，但本輪未做頻率或級別映射，不計入精確能力數。
- 實讀 Unit02_Final_Working_Package(1).zip SHA256 129d235548678fe3a2d7d2bb6bd49d62066438e681cf058c9d7c93d07adb43d3、CRC clean；Q2/Q3 162 morphology rows、Q4 50 chunks rows、Q6 3726 distinct sentence IDs、Q7 162 structural scene candidates（不可當canonical或runtime scene）、Q8 IDENTIFY/DESCRIBE/QUANTITY_PLURALITY 3 functions；Q10 inventory 1730 unique IDs：WRITING1030、READING538、SPEAKING162、LISTENING0；全1730 audio_required=false/speaking_capture_enabled=false；162 speaking均NOT_RUNTIME_CONNECTED。Q10 Runtime_Form_Plan 640 distinct selected IDs與inventory join：WRITING384、READING256、SPEAKING0、LISTENING0；10 task families each64；GUIDED/REDUCED_SUPPORT/INDEPENDENT/TRANSFER each160。這是該歷史交付包真實內容，不宣稱當前main或真人執行。
- 教學樣本直接回讀Form01 scene_slot1全部10 families與Form13 slot1全部10 families（20筆非全庫語意驗收）。Form01 morphology book→books、error correction two drink→two drinks、productive horse→I can see two horses.（唯一accepted answer）；Form13 productive cue bath + Start with: I can see two ...，context gap There are two ___ + singular cue mouth，transfer cue boy + say you can see two of them。結論：受控文法、詞形、語意辨識供應充足；TRANSFER標籤不能等同陌生自由表達；部分保留句首/詞形提示，應分離同結構新詞、撤除支援、真正新情境/自主表達與延後保留，不否定原文法訓練功能。單一accepted answer如 I can see two horses. 對固定frame合法，但自由溝通可接受 I see two horses. 等合法等義變化。先驗證任務目標再判定，不修改既有正式題。
- GitHub main重新實讀Unit01 content contract ulga/graph/a1fs_v1_razq01b_unit01_content_contract.json blob32ba2b6f9405783a5ed21354cec1991f551a7948（原提案status，不能以其單獨證明最新核准）；KET99 final_source_manifest blobf588a28c9d993f8a3a6a15f7a643ed6ec8f754ed、final_validation_result blobfd2544fc7c93bba3a12460ed0925f73e8954287d，99/99 P004–P102、64798 cues、raw_srt_committed=false、normalized_text_committed=false、non_authoritative。runtime/sequence.json exact main locator 404（不推定資料消失）。Unit01/03–05完整最新題庫、RAZ A-W原文、KET四技能原SRT/音訊、Current/Spoken/Pattern360全正文未本輪取回；歷史記錄只作定位，標未驗；不要求重傳已可取資料，也不稱已盤點全庫。
- 教育研究來源（本輪重新查閱公開標準/期刊頁摘要，非宣稱全篇系統性文獻回顧）：S01 Council of Europe CEFR descriptor search https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search （A1實際can-do、理解/產出/互動/中介）；S02 Cambridge Pre A1 Starters paper format https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/starters/format/ ；S03 A1 Movers paper format https://www.cambridgeenglish.org/exams-and-tests/qualifications/young-learners/paper/movers/format/ （兒童可觀察任務，非每天考試）；S04 Nation (2007) Four Strands https://doi.org/10.2167/illt039.0 （meaning-focused input/output, language-focused learning, fluency，避免全課程文法題化）；S05 Lyster & Saito (2010) classroom oral CF https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/abs/oral-feedback-in-classroom-sla/4999EE1C8379B2BF026B148EAF373CA1 （15研究827人，prompt促自修具證據，非所有錯誤必須中斷溝通）；S06 van de Pol et al. (2010) scaffolding https://doi.org/10.1007/s10648-010-9127-6 （contingency/fading/transfer of responsibility）；S07 Kim & Webb (2022) spaced practice https://doi.org/10.1111/lang.12479 （延後保留另測，不固定任意天數）；S08 IES WWC foundational skills https://ies.ed.gov/ncee/wwc/PracticeGuide/21 （音韻/解碼/文本，主要為K–3基礎閱讀指引，非台灣EFL直接效果證明）；S09 Boers & Lindstromberg formulaic sequences intervention review https://www.cambridge.org/core/journals/annual-review-of-applied-linguistics/article/abs/experimental-and-intervention-studies-on-formulaic-sequences-in-a-second-language/A2ACDF54604CFAC4443240748360C403 （語塊教學研究，不能以safe inventory代表口語掌握）；S10 ReCALL voice AI chatbot systematic meta-synthesis https://www.cambridge.org/core/journals/recall/article/use-of-artificially-intelligent-chatbots-in-english-language-learning-a-systematic-metasynthesis-study-of-articles-published-between-2010-and-2024/118654390007CCA33DEAD142D45C8D4F （57研究，ASR辨識/互動自然度/feedback問題）；S11 GenAI SLA meta-analysis https://doi.org/10.1111/jcal.70060 （41研究3515人，非本原型兒童學習成效證明）。
- 八領域能力覆蓋總表（沿用既有20節點，非另立八單元；下列均為素材/任務可用性與待驗，不宣稱學習完成率）：
  1. Grammar：EGP109、U01/U02受控文法題，已讀實際U02題；以形式/語意/自主組句區別，需未知新情境及真實產出；S01/S04/S05。
  2. Vocabulary：EVP784、U02 morphology162、NGSL待映射；區分聽懂、讀懂、詞義選擇、主動提取、語境使用；S01/S04/S07。
  3. Chunks：safe A1 76、U02 Q4 50 rows；以固定功能語塊到替換/重組/自主使用，不強制先拆全部grammar；S04/S09。
  4. Speaking：U02 162未連runtime且無capture；既有Unit03 Layer2/Spoken360歷史待正文；短答自然性、擴句、指涉、問答、主動詢問、可懂度需真實語音；S02/S03/S05/S10。
  5. Listening：U02 0，KET99僅metadata、KET四技能raw待定位；聽辨、指令、資訊提取、情境理解用實際音訊，不展示文字答案；S01/S02/S03/S10。
  6. Reading：U02 256 selected label多詞形文法，RAZ/Current360待正文；區分解碼、詞義、句意、跨句指涉、短文理解；S01/S03/S08。
  7. Writing：U02 384 selected label多受控形式，需自主句/連句/短訊息及多合法答案；S01/S03/S04/S06。
  8. Adaptive tutoring：既有M1–M5候選證據/F01/F02有界原型，需診斷→針對性支援→撤除→新情境→延後再測；保留音韻/拼讀、互動、中介為既有跨域節點而非新增單元；S01/S05/S06/S07。
- 下一輪 ELAI-R02 = Unit01–Unit05 ExistingMaterialToPedagogicalLessonPilot；先定位既有U01–05正文，從已驗U02實際題目與前後單元授權資源組一個可由家長/AI導師直接帶領的情境教學樣例（非題量擴張），比較辨識/有支援/獨立產出/陌生遷移/延後再測，記錄具體提示及可接受答案，明列audio/phonics缺口；只在必要時補素材，不直接生800題、不再寫模型介面。ELAI-R01=COMPLETE_SCOPED_WITH_GAPS；8研究領域均有初步來源定位，不是8/8教學驗收。四技能真人學習證據NOT_TESTED，未建立全庫百分比或新的掌握門檻。此輪只有原累積會議紀錄追加，未改V1資產或研究程式。


## 66. 追加交握｜ELAI-R02｜2026-12-10｜My School Bag：Unit01–05 累積式情境課程樣例

- 使用者「下一輪」。延續ELAI-R01的純英文教學方向，不再增加模型介面/18題測試/Windows回歸。前文件head a255a66190f6a30c3ac91e7dc6ae2a6aefbd9e2a、CI [{"id":48513082141,"status":"completed","conclusion":"success"}]；PR749仍未合併；PT-R58-FIX01 research head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE，V1 KEEP、V2 EFFECTIVE=false、A2 LOCKED。
- 原始資料回讀：Unit02_Final_Working_Package(1).zip SHA256 129d235548678fe3a2d7d2bb6bd49d62066438e681cf058c9d7c93d07adb43d3。Q01 plain-s only，排除-es/-ies/-ves/-oes/irregular；Q05 U01-P2 I can see、SP_000003 I have。Q6原始ADMITTED sentence IDs：U02-SENT-098A31C40AD3AEFD I can see two books.；U02-SENT-D12B42F6FE1B9168 I have two books.；U02-SENT-5D0B2A9E5BEC69A9 I can see two pens.；U02-SENT-0F25BE23A0A29125 I have two pens.；U02-SENT-2299B35F2007E14E I can see two bags.；U02-SENT-C1723734116A1D8F I can see two red books.（備用）。Q10 F1原題U02QB02-U02-PF01-PLURAL-FORM-PRODUCTION-BOOK（EGP1741163711821x759916598484829700、EVP v_233）；F2原題U02QB02-U02-PF05-NUMBER-PLURAL-NOUN-BOOK（EGP1741163711539x384428957229715900、EVP v_233）。另核對PEN、BAG的同類原題與SPEAK-PLURAL-FORM-PEN原候選，後者無文字correct_answer及無語音capture，不能當真人口語評量。
- U01由本地凍結R04R1 manifest SHA256 ece724682e397588d126133bcd895f896694586d9c7b067f0f45648c00e29112回讀U01-SENT-10A62FAB4B579AA8 This is a book.、U01-SENT-1C29ABFD5F33C42D The book is in the bag.（歷史來源投影，非Unit01最新全庫稽核）。直接回讀《修正 Layer2 代名詞覆蓋.txt》SHA256 e879e333f1dc76039bed944e6acb655d387ba7776451e4b2c8789fb8f945f770及《延續 Unit04 Q10R1.txt》SHA256 a5e62ef349e3c63b41e2ac6712ece4b8dca46233433341840f677094e2b4879d，指涉先於代名詞、場景先行、多句組織及in/on/under等來源範圍；Project/Library搜尋找到unit05_answer_key_816.pdf局部Q383 It is in the bag.、Q377 We are at school early in the morning.、Q245 Mark is not sad now.。未找到可完整核對的U03–05最新權威正文，故跨單元組合全部RESEARCH_LESSON_CANDIDATE，不直接准入新正式教材，不聲稱完整覆蓋。
- 教學研究：本輪查閱Council of Europe CEFR A1 descriptor search https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search 與global scale https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale （熟悉實物、簡單問答及慢速指令）；Nation (2007) Four Strands https://doi.org/10.2167/illt039.0 （meaning-focused input/output、language-focused learning、fluency，整體平衡並非每課必須四等分）；Lyster & Saito (2010) https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/abs/oral-feedback-in-classroom-sla/4999EE1C8379B2BF026B148EAF373CA1 （15研究827人，支持回饋及自修）。沿用R01的van de Pol scaffolding及Kim & Webb spaced practice來源。查閱公開頁摘要/能力描述，非全篇系統回顧，不將研究直接當本課成效。
- 實際教案交付 ELAI_R02_My_School_Bag.md，9810 bytes，SHA256 b6eac78e55a0a2eff24c1712bf9abb3687e44854f7a4706df38b3f2a8f25fb65，UTF-8可讀，留在對話，無新增registry或正式題庫。適用已學U01–05學生；20–25分鐘為可調整試行時長。家長實物與真人朗讀即可，不需新軟體。13個活動ID（D1/D2、L1/L2/R1、F1/F2/F3、S1/S2/W1、T1/R2）加一次熟悉訊息流暢度練習。先診斷、理解、針對性形式補強、獨立產出、支援撤除、新情境及延後再測。口語要實際聽學生說、聽力不展示文字、未觀察不得評分；閱讀理解非拼讀能力證明。
- 可直接執行的課程：D1出示一本/兩本書問 What can you see?，接受自然短答；D2兩本書放入書包問 Where are the books?；L1只朗讀 Put two pens in the bag.、L2 Put a book on the desk.，學生動作、記錄是否重聽；R1閱讀 I have two books. The books are in my bag. They are not on the desk.，問數量/位置/They指涉。F1 book→books、F2 books/two排序、F3 They is in the bag. 自修（先確定指涉）。S1持兩枝筆要求完整句告知持有物件，I have two pens.等自然等義句可接受；S2再描述所在位置兩句；W1不提供句首，寫兩句書在書包、不在桌上。T1兩個書包放椅子下，已知bag/chair/under才使用，無句首/選項/示範，觀察數量、位置、否定；若學生曾曝光，不能當陌生題。R2隔日或約一週另換實物無提示再測，時間是試行選擇，不是研究硬性門檻。流暢度以已熟悉口頭任務練習，不以速度當掌握。
- 7個實際錯誤處理示例：two book→One book, two ...?；S1 two pens→請完整句（溝通已達成、形式未完成）；They is→檢查BE；It is（兩枝筆）→One pen or both pens?先澄清；They are on the desk（實際在包內）→位置語意而非BE問題；少否定資訊→Where are they not?；I don't know→先確認詞彙再支援，不直接判文法不會。提示、選項、句首、完整示範均記支援；同題修正不等於獨立，使用自然變體不判錯；若明確名詞替代they，溝通可過但代名詞證據未取得。
- 記錄每題日期/原回答或動作/目標技能/內容/形式/指涉/支援/自修/新情境/延後再測。至少分辨未教、未觀察、需支援、獨立成功與延後保留；不建立任意掌握百分比。一個樣例只能提供局部學習證據，不是整個A1四技能驗收。教案設計完成，有實際原始素材對照；真人試教0、音訊實測0、模型推論0，完整U03–05 authority未取得。下一輪 ELAI-R03 = MySchoolBag_LearnerTrialAndErrorEvidence（可由家長實物＋真人朗讀或AI口語對話帶領，記錄初答／引導後／陌生題回答；如未取得真人資料，僅能教案試行設計/來源補驗，不能宣稱學習成效）。不生成800題、不擴大研究架構。


## 67. 追加交握｜ELAI-R03｜2026-12-10｜歷史真人書面證據回溯與有界試教入口

- 使用者「下一輪」。實際回讀前輪 ELAI_R02_My_School_Bag.md（9810 bytes；本輪讀全文），保持原13活動及教師答案隔離。前文件head 5e27f4e73159a74fe15b6896a1f571df7186a5cf，CI [{"id":48514768308,"status":"completed","conclusion":"success"}]，PR749未合併；research bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 FREEZE，模型接入PAUSE，V1 KEEP。無新題庫/程式/API。
- 從既有 Korbel_Unit05_練習歷史對話找回2026-10-25 Unit05 Lesson4 Q1–Q3原始學生作答，Q4來自既有專案對話上下文。四個三句翻譯任務共12句；屬回溯書面翻譯證據，非新My School Bag教案試教、非口語/聽力、非獨立無支援已驗。資料為使用者提交的答句紀錄，非助手示範。原Q1三句皆正確；Q2身分複數補語friend誤單數、classroom拼字；Q3 happy拼字；Q4所有格his大小寫。4個可見錯誤分布於4句，8/12句無可見錯誤。避免把大小寫當成代名詞語法不會。
- 分項人工式回溯計數：12/12 BE agreement、8/8 主詞代名詞及指涉（含並列主詞中的代名詞）、4/4否定句、7/7位置介系詞（不把拼字誤算位置語意錯）、3/4身分描述名詞補語數一致、8/12整句無可見錯誤。分母是樣本中實際可觀察機會、相互重疊，無全A1百分比、無掌握判定；沒有足夠證據證明拼字錯是穩定弱點而非打字失誤。Q2→Q3後續出現friends正確，僅相鄰題正確表現，無法證明批改造成持久學習；Q2自修未見，Q3/Q4自修未取得，延後保留/自主口語/真實聽力NOT_TESTED。
- 教學決策：先針對身分補語單複數安排無句首的新書面翻譯情境，不重複全部BE題。保留初答，必要時先引導one friend / two friends，再以未曝光且已知詞彙的新題觀察無直接支援產出。拼字先查是否偶發，提示後自修與隔日另測分開；his大小寫只做局部提醒。以既有 My School Bag D1/D2、S1/S2、W1、T1/R2後續實物課驗證從翻譯到真實互動；本輪沒有實際新學生回答，不假造試教或學習成效。新情境候選為「那兩個男孩是我的同學。他們不在教室裡。他們在圖書館裡很開心。」只在學生已知boy/classmate/library時使用；不展示答案，若不熟詞彙需換已學詞或記支援。這是有界診斷任務，不是正式教材准入或全新陌生題證明。
- ELAI-R03 RETROSPECTIVE_WRITTEN_AUDIT=COMPLETE_SCOPED；NEW_LEARNER_TRIAL=NOT_TESTED；MODEL_CALLS=0；NEXT_RESUME_TASK=ELAI-R03_LiveLearnerInitialResponseAndTargetedRemediation。等待真人初答，非繼續重複工程或新增模擬案例。只追加此會議紀錄。


## 68. 追加交握｜EDU01–EDU05 原始主線恢復稽核｜2026-12-10

- 使用者指出ELAI方向往回走，回讀原《英文系統相容性研究_01.pdf》第1–5、14–19、97–102、120–126頁後核准下一輪。此次重新直接讀取同一PDF第101–105、109–111頁核對原EDU01–05定義及R04R1實際狀態；第15–16頁原20候選能力節點、27依賴（18 REQUIRES_COMPONENT、8 SUPPORTS、1 SCAFFOLD），第16–18頁原My School Bag情境，M1–M5證據分類皆KEEP，不另立新架構或重新盤點。ELAI-R01–03保留稽核及真人書面證據作參考，ARCHIVED_NO_EXPANSION；不續ELAI-R04，不將完成Unit01–05設為V2口語必要條件。原24單元V1 KEEP，V2能力導向跨單元調用，前置能力依任務而非單元序號。PT-R58-FIX01研究成果保留，模型API/live provider/反覆18題/Windows重跑PAUSE，正式獨立模型與語意/真人驗收門檻未撤銷。
- 固定研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5，實讀manifest blob efcfd3dc3b0bfec0b0c7f86a0efb094d93d74354、successor blob 92a149685fe5f127b17aa481c44aa09450a4035d、guard/scorer blob 15da9ab733ff12cba6ade6d0c07b42d2fa2b71a7、check_guard_r58 blob df1f3307d15c16873e218ceabe7ad10864c7b58d、plan blob 9e804ee30899a53c3d372d6f73e346a87b7246be、check_shadow_r56 blob 0127b5f5562dbf8bac9e46acc8dfa72dc8291e20。14 tasks、4 target_scope、FORM 6固定主線/MEANING 2固定主線/6補救題，非全20節點實作。前文件head 3ea21b223446ae3fab23b687c8b29fe8971e0f02 CI [{"id":48515316028,"status":"completed","conclusion":"success"}]，PR749 OPEN unmerged。
- 本輪實際以V8執行GitHub直接取得的legacy_engine/successor/pure guard及manifest/plan，9條路徑均走至completed、73次submit；CONTINUE51/CUE8/EXPAND1/MODEL3/REVIEW7/CLARIFY2/RECAST1，8筆review records仍PENDING_HUMAN。只是引擎重播，不是原生Node CLI或新瀏覽器驗收，不聲稱73條完整assertion或真人表現。另實跑6個B03回答變體、5個B04回答變體、3條B04不同錯誤後自修路徑（每條5次submit，包含相同3個準備題）；非新模型推論。
- EDU01 部分完成：現實際baseline score仍meaning/form/communication/pass；F01五軸存在shadow契約，未接管教學。實跑B03 I can see a red pen here. → UNKNOWN/MANUAL_REVIEW；I can see a pen. → meaning PARTIAL/form UNKNOWN；I cannot see a red pen. → UNKNOWN；I see a red pen.→PASS。正確延伸/否定/省略辨識不足，應避免再堆疊字串規則。原PT-R58比較及guard成果KEEP，不重計分。EDU04 有界完成：FORM與MEANING分開、已知語境短答可通過、文法訓練要求形式；現main仍兩條固定模式序列，未實現同一次自然對話中動態切換教學焦點。
- EDU02 固定規則原型部分完成：probeIds由goal、B02固定R02V/R02、B03 ARTICLE_SELECTION→R03A、其餘t.probe決定；缺乏診斷假設、依能力圖譜和先備技能的跨單元素材檢索、曝光判斷。實跑B04 The book are in the bag.（BE_AGREEMENT/CUE）、The book is on the bag.（LOCATION_MEANING/CUE）、in the bag（CLAUSE_INCOMPLETE/EXPAND）三路均在自修The book is in the bag.後進R04 The pen is in the bag.。R04可同時驗多構件，不判定題本身錯誤；目前沒有依具體弱點隔離對照與診斷構件的選擇能力。不能用題型標籤推定已掌握或用同題提示後答對當獨立證據。
- EDU03 有界閉環：可澄清、保留原答PENDING、連接新題rechecks；無真正review resolution、持久化學習者狀態與延後取證。reassessment/transfer答錯時只review並移到後續題，未形成持續補救。8筆review不是8個不同知識點，也不是程式失敗。F02歷史介入與當前獨立性已在shadow保留，真人先備詞彙、曝光及retention仍未驗。
- EDU05 規則原型有界PASS，真正AI教學未完成：shadowEvaluate可注入unverified provider，guard僅記錄與阻擋；候選模型輸出不能改選task/feedback/進度，實際由固定main/queue/stage和cues決策。未能以當下能力證據從既有語料選擇下一步教學或自主對話，並非重新命名V1可解決。保留所有安全鎖，V1 KEEP、V2_SHADOW_ONLY=true、EFFECTIVE=false、EXECUTION_ALLOWED=false、A2_LOCKED，新增真人/模型推論0。
- 本輪稽核完成，不改程式/教材/原圖譜、不再建新的研究系列。唯一下一步=原EDU02：從既有能力圖譜及已核准教材ID做錯誤構件與補救素材適配，優先使用本輪三個B04已重現錯誤（BE一致/位置語意/完整表達），核對相同詞彙先備、明確能力目標、不同適切補救/對照與未知先澄清，並用既有原始材料比對實際素材選擇；缺完整正文時標未驗而非自造。只做一個有界決策比較，先看是否比固定R04有實質教學改善，再決定接回原EDU03/05；不先新增API、UI、JSON欄位、題量目標或平行引擎。需保留原R04有效通用用途；不宣稱隔離對照已證明真人學習效果。


## 69. 追加交握｜EDU02｜2026-12-10｜Error-specific remediation / existing asset selection

- 使用者「下一輪」延續第68節，限定三種已重現B04錯誤的有界教學決策比較，不重跑原9條路徑/18題、不開新研究系列。研究head bdde56fde45d59db0b609f48ec9f2eb877f4e9a5 KEEP，前文件head f5d4c5d8cbde532e510c6c306c910f56bf0600f7 CI [{"id":48543852853,"status":"completed","conclusion":"success"}]，PR749 OPEN unmerged。ELAI-R01–03 archived，原V1及V2 20節點/27依賴保留，不增加能力節點、JSON schema、API或題庫。原第37節PT-R33節點/邊表本輪已重新讀取：O6基本子句組合（EGP179,181,183,1030,1186,1188,1216）、O5片語組合、O7問句及語義回應、O8指涉、L6書面產出；O5→O6僅需要該片語構件才為先備，O3→O6只適用口語提取，不要求完成前置整個節點。這是書面例句，不宣稱口語能力。EGP938介系詞片語由原PDF p18及前期來源投影沿用，非本輪重讀Excel全部列。三種錯誤均涉及O6的不同操作，位置語意亦涉及O5組合及詞義辨識；保留原節點ID，不把O6粗粒度等同所有操作掌握。
- 實際定位及閱讀來源：Project/Library unit01_full3805_sentence_pool_capability_index.json（file_00000000f4d08209ac9add3441812166），第20443行附近 U01-SENT-1C29ABFD5F33C42D The book is in the bag. canonical_admission_status=ADMITTED；The book is on the bag. exact find 0（只限此搜尋，不推定全庫無on）。unit05_answer_key_816.pdf（file_000000009dc4821183f78cb9315e4d4f），實讀p2 Q017 Fix the be form / We are classmates. / are；find p23 Q383 Fix the be form / It is in the bag. / is，保留完整來源頁，只有教師答案及焦點，沒有學生題幹/完整admission lineage，不能直接派發Q383原題。Unit04_Current360_ReadAloud.pdf（file_00000000eedc8206bf2cd73ac17c3758）p2 U04-NEB-E001 SCENE_DESCRIPTION、Leo bedroom、His book is on the chair.，歷史閱讀教材原文。Unit04_Pattern360_360(1).json（file_0000000037ac8207bbec4cf512fe01cb）E348 source passage Lucy wants to start her homework. The book is inside her backpack, and the backpack is on the chair. The cat stays under the table.，reader_entry_id U04-PATTERN360-E348，family A The book is inside the backpack, and the backpack is on the chair.，family C Where is the book? / It's inside the backpack.，lines16083–16111；另E132 family C Where is the bag? / It's under the chair.（6201–6229）可作後續對照，非本輪必要。上述來源均為實讀正文/答案，不把全文最新main或執行准入稱已驗；E348詞彙inside/backpack/chair可能增加負荷，未查學生個人先備。原第68節實測三錯皆選R04 The pen is in the bag. 保留為共同的整句新題證據候選，不改原題。
- 決策比較A（BE_AGREEMENT）：The book are in the bag.，本次位置意思正確，主詞單數與are不一致；診斷假設為BE selection，非確認長期弱點。優先由同一ADMITTED原句派生局部口頭/書面is/are選擇或自修，固定book/bag/in，不先教介系詞；Q383教師模型作為後續候選、Q017提供plural contrast（we/classmates需先確認詞義，不把we等同plural NP能力）。可使用同一書本/書包作單數與複數對照，屬教學操作改編非新增正式題。若理解單複數不明，先驗證該構件，不強制完成Unit02。支援後自修保留M2，R04新題只有未提示、詞彙已知、未曝光才能取得對應M3候選。
- B（LOCATION_MEANING）：The book is on the bag.，BE及完整句式本次成立，位置與已知目標矛盾；先固定book/bag，以移動實物辨認in/on，區分詞義理解與書面產出。U01原句及學生原始錯句作正反語境（錯句在另一實際擺放下可成立，不將on本身判文法錯）；先不派E348，因inside/backpack/chair先備未知。Current360 E001及Pattern E348已讀可作後續不同位置/物件的遷移素材，後者inside≠本次in詞形完全相同；只在詞義確認後使用，不能用閱讀文本可見答案測獨立產出。
- C（CLAUSE_INCOMPLETE）：In the bag.，已知指涉時溝通成功，FORM完整表達未達，不判位置詞義不會。優先請補出物件與BE，保留原片語；可用E348 Family C完整問答作後續模型（先備確認後），不得把它當未揭露答案的新題；MEANING任務允許短答/可選擴句，不因短答自動補救。三路針對性支援後皆可回原R04綜合再測；若R04仍錯，根據實際構件重新診斷，而非當場無限循環。
- 對照結果（GPT-6.2同上下文人工式教學決策，非獨立模型或真人實驗）：原固定策略3錯誤類型→1共同再測；本輪3類→3個不同的首要診斷操作（形式配對/詞義對比/獨立組句），各有實際既有來源，3/3找到來源支援、3/3首要操作可用已知book/bag/in等舊材料設計，尚未取得真正學生詞彙先備/曝光證據；3/3改編操作均非已核准獨立新題；完整自動題目檢索/排程/獨立模型/真人學習結果均0，沒有量化改善率或新程式PASS。未知原因先澄清，已知錯誤也只作診斷假設；M1理解、M2支援、M3獨立、M4遷移、M5延後保留沿用，非新增分級。明確區分素材「來源已讀」與「可直接派發」。不需要把每種錯誤變成一套平行題庫。
- EDU02 BOUNDED_SOURCE_SELECTION_AND_DECISION_COMPARISON COMPLETE；動態教學執行 NOT_IMPLEMENTED。下一步原EDU03：沿用A/B/C及原R04，研究再測後仍錯/錯誤改變/未知答案如何更新診斷假設、何時澄清/撤除支援/再取證/保留人工複核的真正多輪決策，不再新增單題案例或重建題庫；利用已凍結原始材料與歷史證據做有界離線決策對照，不能聲稱真人教學完成。保留V1 KEEP、V2 SHADOW_ONLY=true、EFFECTIVE=false、EXECUTION_ALLOWED=false、A2_LOCKED。此次只追加原累積會議紀錄，無教材、程式或模型接入修改。
