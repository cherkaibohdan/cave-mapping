# 09 — Brazil: cave surveys in environmental licensing (iron ore, Carajás and the Quadrilátero Ferrífero)

**Question:** Is Brazilian licensing-driven cave survey work (espeleotopografia) a real, reachable, paying market for scan-to-map software, and who would be the first customer?
**Date:** 2026-09-22. **Method:** Portuguese and English web search. Primary sources were downloaded and read in full where possible: the decree texts on planalto.gov.br, CONAMA 347/2004, the SEMAD-MG service instruction, the CECAV 2023-24 statistical yearbook, ICS 2025 Vol. IV (three Brazilian scan-vs-conventional papers plus the CANIE paper), Rev. Bras. Geomorfologia 2023, Rev. Bras. Cartografia 2024, the CECAV licensing handbook (2019), and PNCP tender records.
**Caveat:** Brazilian federal sites (gov.br/icmbio, gov.br/mma, Agência Gov) are currently showing "página temporariamente indisponível … legislação eleitoral" (the October 2026 election blackout). The CECAV yearbook was retrieved through the Wayback Machine. **Nothing here is invented. Where a number is an estimate of ours, it is labelled "OUR ESTIMATE".**

---

## Verdict

**Yes, but it is a small, concentrated niche.** Nothing here will produce venture-scale revenue on its own. It is a good place to find a first paying design partner.

- **The demand is created by regulation and is recurring.** Every cave within the directly affected area of a licensed project, plus a 250 m buffer, must be mapped to a set precision grade. Minas Gerais explicitly requires georeferenced maps at BCRA 4C or 5D, and the federal handbook points to 4C as the minimum. The map's area and volume figures feed straight into the legal relevance classification. That classification decides whether a mine can remove the cave ([SEMAD-MG IS 08/2017](https://williamfreire.com.br/wp-content/uploads/2017/06/IS_08-2017_-_Cavidades.pdf); [CECAV/Cruz & Piló 2019](https://web.archive.org/web/2024id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cecav/publicacoes/espeleologia_e_licenciamento_ambiental.pdf); [Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)).
- **The work is already moving to SLAM, and drafting is now the manual step.** Vale's speleology unit and its consultancies use GeoSLAM ZEB Revo/GO and Leica BLK2GO. Their published workflow runs through CloudCompare, 3DReshaper, Cyclone 3DR or RiSCAN Pro and ends with hand vectorisation in AutoCAD or ZWCAD. One paper says outright that drops, blocks and speleothems had to be vectorised by hand ([ICS 2025 Vol IV, pp. 124-128, 195-199, 264-268](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). That is exactly the step our product automates.
- **The volume is modest.** There are about 28,400 registered caves. About 11,400 lie in mining-title polygons. Roughly 1,300-2,700 new caves are registered per year. Carajás alone has 1,758 conventionally mapped caves in Vale's licensing database, with a median horizontal projection of 17.5 m ([CANIE paper, ICS 2025](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf); [CECAV Anuário 2023-24](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf); [Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)). Most licensing caves are small, so pricing has to work per cave or per seat, not per kilometre.
- **Who pays.** The customers are about a dozen specialist consultancies, most based in Belo Horizonte / Nova Lima, and Vale's in-house speleology management, which has 25 professionals ([Vale](https://vale.com/w/imagens-de-cavernas-de-carajas-protegidas-pela-vale-farao-parte-de-livro-a-ser-lancado-em-2024)). These firms already buy point-cloud and CAD software.
- **Policy is moving, which is a tailwind with some risk.** On 30 June 2026 the federal government announced a new cave decree. It sets a 30-day ICMBio deadline, updates the classification criteria and is pitched as unlocking "30-35% of the mining sector" ([CNN Brasil](https://www.cnnbrasil.com.br/infra/governo-anuncia-decreto-para-modernizar-regra-sobre-cavidades-naturais/)). Faster, more contested classification raises the stakes on accurate area and volume numbers.

**Recommended first customer:** a Belo Horizonte consultancy that already scans caves for Vale and has publicly complained about manual vectorisation. **Ativo Ambiental** (BLK2GO) is the clearest case, followed by **Brandt Meio Ambiente**, which runs a GeoSLAM ZEB GO and has a Parauapebas office. The deal would be a paid pilot: convert their existing SLAM clouds into BCRA-XD plan, profile and section drawings plus speleometrics (PH, area, volume) that match their CAD template. The most valuable champion is Vale's Gerência de Espeleologia (Nova Lima). Its staff co-author every one of these papers and control which methods their contractors use.

---

## 1. Legal basis

### 1.1 The instruments

| Instrument | What it does | Source |
|---|---|---|
| Constitution art. 20, X | Caves are property of the Union | cited in [Fernandes et al. 2023, RBG](https://rbgeomorfologia.org.br/rbg/article/view/2315) |
| CONAMA Res. 347/2004 | Creates **CANIE** (national cave register). Caves named in licensing processes must be pre-registered in CANIE (art. 3 §). Projects affecting relevant caves or their influence area depend on licensing, and the agency "poderá exigir estudos específicos, às expensas do empreendedor" (art. 4) | [CONAMA 347/2004](https://conama.mma.gov.br/?option=com_sisconama&task=arquivo.download&id=443) |
| Decreto 99.556/1990 as amended by **Decreto 6.640/2008** | Relevance grades: maximum, high, medium, low. Art. 3: maximum-relevance caves "não podem ser objeto de impactos negativos irreversíveis". Art. 4: high/medium/low may be impacted "mediante licenciamento ambiental". Art. 5: MMA sets the classification methodology | [D6640 (planalto)](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/decreto/d6640.htm) |
| **Decreto 10.935/2022** | Revoked 99.556 (art. 12). Keeps the four relevance grades based on attributes "avaliados sob enfoque regional e local" (art. 2). Art. 4 allowed irreversible impacts even on maximum-relevance caves (for public-utility projects etc.). Art. 8: a new joint MMA/MME/MInfra act is to set the methodology | [D10935 (planalto)](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/D10935.htm) |
| **IN MMA 2/2017** | Relevance-classification methodology still in use. Speleometric attributes (horizontal projection, height difference, area, volume) are compared with the local/regional sample. Values above **8× the median** make a cave maximum relevance on "dimensões notáveis". Percentiles 20/50 split low/medium/high | [IN 2/2017 (DOU)](https://www.in.gov.br/materia/-/asset_publisher/Kujrw0TZC2Mb/content/id/19272154/do1-2017-09-01-instrucao-normativa-n-2-de-30-de-agosto-de-2017-19272042); summary of the rules in [Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241) |
| IN ICMBio 1/2017 | Speleological compensation procedures (cited) | [IBEAS/CONRESOL 2023](https://www.ibeas.org.br/conresol/conresol2023/XV-009.pdf) |
| SEMAD-MG Instrução de Serviço 08/2017 | Minas Gerais procedure and terms of reference for licensing near caves (see 1.2) | [IS 08/2017](https://williamfreire.com.br/wp-content/uploads/2017/06/IS_08-2017_-_Cavidades.pdf) |

**Scope of mapping.** Mining companies inventory every cave whose 250 m radius intercepts the directly or indirectly affected area, whatever its relevance ([Fernandes et al. 2023 citing Salum 2013](https://rbgeomorfologia.org.br/rbg/article/view/2315)). The diagnostic covers the ADA plus a 250 m buffer, and "todas as cavidades identificadas devem ser caracterizadas e topografadas com um grau mínimo de precisão" ([IBEAS/CONRESOL 2023](https://www.ibeas.org.br/conresol/conresol2023/XV-009.pdf)).

### 1.2 What is required of the map

- **Minas Gerais (SEMAD IS 08/2017, Anexo II):** "Mapas topográficos georreferenciados das cavidades … em escala compatível com a visualização das feições morfológicas … apresentados com **grau de precisão 4C ou 5D**". It also requires a map of each cave's horizontal projection plus a 250 m convex buffer over satellite imagery, a digital file (shp/gtm/kml, UTM, SIRGAS 2000), a photo report, the entrance "base zero" GPS fix (max 15 m error) and CANIE registration proof. Features that do not qualify as caves get a **croqui 2C** ([IS 08/2017](https://williamfreire.com.br/wp-content/uploads/2017/06/IS_08-2017_-_Cavidades.pdf)). *Uncertainty: this is the 2017 instruction. We did not confirm whether SEMAD/FEAM has replaced it since.*
- **Federal practice (CECAV handbook, 2019):** in remote-area prospecting some teams already map "seguindo, no mínimo, o grau 4C (BCRA), ou mesmo o grau 5D". Detailed maps are done in the diagnostic phase, "já que o investimento de recursos humanos e financeiros para a realização de mapas detalhados é alto". A survey team is typically 3-5 speleologists ([Cruz & Piló (orgs.), Espeleologia e Licenciamento Ambiental, ICMBio/CECAV 2019](https://web.archive.org/web/2024id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cecav/publicacoes/espeleologia_e_licenciamento_ambiental.pdf)).
- **Deliverables in practice:** plan, longitudinal and cross sections, entrance georeference, and speleometrics (area, volume, horizontal projection, height difference, precision grade), plus geology, biology and archaeology notes ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315)). CANIE "Nível 3" means a cave "devidamente topografada, com mapa inserido e disponibilizado no Cadastro" ([Cruz & Costa Neto, ICS 2025 Vol IV p. 154](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)).
- **BCRA does not cover LiDAR.** "Os três sistemas de classificação … (BCRA, IUS e ASF) ainda não contemplam os métodos … modernos" ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315)). Practitioners label SLAM maps "BCRA XD" by convention ([Lima, ICS 2025 p. 197](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf); [Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)).
- **Why accuracy matters commercially:** the area and volume on the map feed the 8×-median test. In Carajás the regional max-relevance thresholds were **PH 140 m, area 370 m², volume 488 m³** ([Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)). The Manso paper warns that its 6.5% (area) and 10.9% (volume) differences between methods "can be decisive in classifying a cave as of maximum relevance" ([Lima, ICS 2025 p. 195](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)).

### 1.3 Status of Decreto 10.935/2022

- In January 2022 Justice Lewandowski suspended arts. 4 (I-IV) and 6. The STF plenary confirmed the injunction, and the ADPF 935 judgment concluded on **26 April 2024**. That restored art. 3 of 99.556 as amended by 6.640, so **maximum-relevance caves are again untouchable** ([STF](https://portal.stf.jus.br/noticias/verNoticiaDetalhe.asp?idConteudo=534438&ori=1); [Rocha Cerqueira](https://rochacerqueira.com.br/decreto-federal-10-935-2022/); [William Freire](https://williamfreire.com.br/areas-do-direito/direito-ambiental/plenario-do-stf-suspende-parcialmente-decreto-que-permitia-intervencao-em-cavidades-naturais-subterraneas/)).
- On 15 Sep 2025 Justice Zanin suspended ADPFs 935/937 for 90 days because the Presidency was preparing a replacement text (per search-result summary of [STF process page](https://portal.stf.jus.br/processos/detalhe.asp?incidente=6331624); *not independently read, so treat as uncertain*).
- On **30 June 2026** MME minister Silveira announced a new decree, written with the MMA. It would set a 30-day ICMBio response deadline, add technical rules for "occluded" cavities, update the classification criteria, and "unlock 30-35% of the mining sector", with iron ore and limestone most affected ([CNN Brasil](https://www.cnnbrasil.com.br/infra/governo-anuncia-decreto-para-modernizar-regra-sobre-cavidades-naturais/); [Mercado Comum](https://mercadocomum.com/governo-federal-anuncia-decreto-para-modernizar-regra-sobre-cavidades-naturais-e-destravar-ate-35-do-setor-mineral/)). **UNCERTAIN: we could not confirm publication or a decree number as of 22 Sep 2026.** The MMA news page "Governo Federal atualiza a legislação de cavidades" exists but is election-blacked-out ([MMA](https://www.gov.br/mma/pt-br/noticias/governo-federal-atualiza-a-legislacao-de-cavidades-naturais-subterraneas)).
- Separately, the General Environmental Licensing Law (**Lei 15.190/2025**, 8 Aug 2025) was enacted with 63 vetoes, most of which Congress later overrode. The SBE warned it may weaken cave protection ([Senado](https://www12.senado.leg.br/noticias/materias/2025/08/08/publicada-lei-do-licenciamento-ambiental-com-63-vetos); [SBE note](https://ambientedomeio.com/wp-content/uploads/2025/12/7f079-nota_sbe_nova_lei_licenciamento_2025.pdf)). Its effect on cave-survey volume is **unknown**.

**Implication:** every reform so far has changed *which* caves can be removed, not *whether* they must be surveyed and classified. Survey and classification stay mandatory in all versions.

---

## 2. Volume

| Metric | Value | Source |
|---|---|---|
| Caves in CANIE, early 2025 | **28,422**; 453,596 m of surveyed passage recorded | [Cruz & Costa Neto, ICS 2025 Vol IV p. 154](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| Caves at end-2024 (yearbook) | **26,046** | [CECAV Anuário 2023-24](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf) |
| Historic counts | 4,448 (2006 first CECAV base); 10,000th cave in 2012; 11,504 (2014); 18,358 (first yearbook, 2018); 20,000th in 2019; 23,378 (2022 yearbook) | [Anuário 2023-24](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf); [ICS 2025 p. 154](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf); [IBEAS 2023](https://www.ibeas.org.br/conresol/conresol2023/XV-009.pdf) |
| New registrations | 2,668 in 2023-24 (none in 2023: CANIE was offline until May 2024). Average ~1,335/yr over 15 years. 2,376 inserted in January 2025 alone (bulk upload after the relaunch) | [Anuário](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf); [ICS 2025 p. 154](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| By state (end-2024) | MG 12,911 (49.6%), PA 3,224 (12.4%). New in 2023-24: MG 1,882, PA 459. CANIE 2025 figures: MG 13,067, PA 4,448 | [Anuário](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf); [ICS 2025](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| Iron/ferruginous lithology | 3,557 caves (13.66%) in "rochas ferruginosas", plus 1,108 ferruginous+siliciclastic, 453 ferruginous+carbonate and 10 volcanic+ferruginous | [Anuário](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf) |
| **In mining areas** | **11,397 caves (43.76%)** in ANM mining-concession or application polygons, +680 vs 2022 (+6.34%). 16,711 (64%) overlap some licensed-infrastructure type, "explicado pela significativa quantidade de cavidades … provenientes de estudos realizados no contexto do licenciamento ambiental" | [Anuário](https://web.archive.org/web/2025id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cavernas/anuario-estatistico-do-patrimonio-espeleologico-brasileiro/cecav-anuario-estatistico-espeleologico-2023-24.pdf) |
| **Carajás (Vale)** | **1,758 caves** conventionally mapped for licensing in Vale's database: Serra Norte 794, Serra Sul 554, Leste 220, Bocaina 123, Tarzan 60, Rabo-Estrela 7. PH mean 33 m, **median 17.5 m**, max 367 m, total 56,968 m. Area median 46 m². Volume median 61 m³ | [Fernandes et al. 2024, Rev. Bras. Cartografia](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241) |
| Quadrilátero Ferrífero | Regional sample of **980 caves** (>5 m linear development) used in one 2024 relevance study | [Lima, ICS 2025 p. 199](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| One consultancy's output | GeoHorizonte: 3,700+ caves mapped, 29,000+ m of linear development (Oct 2023) | [GeoHorizonte](https://geohorizonte.com.br/) |
| Protected Carajás caves | 377 caves in Parna dos Campos Ferruginosos | [Vale](https://vale.com/w/imagens-de-cavernas-de-carajas-protegidas-pela-vale-farao-parte-de-livro-a-ser-lancado-em-2024) |

**No source gives "caves surveyed per year for licensing."** New CANIE registrations (~1,300-2,700/yr) are the best available proxy. The yearbook says licensing is a major source, but the split is not published. Resurveys of already registered caves (for example re-scanning for relevance reviews, as with Manso and N4WS_0072/73) are also not counted.

**OUR ESTIMATE (illustrative, not sourced):** 1,300-2,700 caves/yr mapped at 4C/5D, at a software fee of US$100-300 per cave, gives US$0.13-0.8M/yr of drafting-software spend in all of Brazil. That is consistent with our earlier finding that the cave-only market is small. A seat-based model (say 10-15 firms × 2-5 seats) lands in the same range. Treat this as a sanity check, not a forecast.

Two scale signals from GeoHorizonte's numbers (29,000 m / 3,700 caves ≈ 8 m average) and Vale's Carajás median of 17.5 m PH: **most licensing caves are tiny**. Speed of turning a scan into a finished, compliant sheet matters more than handling of large systems.

---

## 3. Who does the work, and with what tools

### 3.1 Mining companies in-house

- **Vale** has a "Gerência de Espeleologia e Tecnologia de Ferrosos" (Mina de Águas Claras, Nova Lima) whose staff co-author the methods papers ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315)). It also has a "Licenciamento Ambiental e Espeleologia" function ([ICS 2025 p. 264](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). Vale says it keeps **25 professionals** dedicated to speleology ([Vale](https://vale.com/w/imagens-de-cavernas-de-carajas-protegidas-pela-vale-farao-parte-de-livro-a-ser-lancado-em-2024)). Field survey appears to be contracted out: Tetra Tech ran a 2018 "Validação Espeleométrica com Scanner 3D" for Vale ([Fernandes et al. 2024 refs](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)), and Ativo Ambiental and FCCM scanned caves for Vale (below).
- BHP (via Samarco-related work) supplied data for the Manso cave study ([Lima, ICS 2025 p. 199](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). Samarco, Gerdau, Votorantim, CSN, Anglo, Usiminas and Centaurus Metals appear as consultancy clients (section 7).

### 3.2 Scanners and software actually documented

| Who | Scanner | Processing to drafting chain | Source |
|---|---|---|---|
| Vale / FCCM (Serra Norte, 2023) | GeoSLAM ZEB Revo (Horizon) | CloudCompare (clean, subsample, normals, Poisson mesh) → extract plan, profile and sections → **AutoCAD layout** | [ICS 2025 pp. 124-128](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| Vale (Carajás, 60 caves) | GeoSLAM ZEB Revo | **3DReshaper** (1-5 h per cloud to a 3D surface) + **AutoCAD 2019** for maps and speleometrics | [Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241) |
| Brandt / Underground Speleology (Manso, 2022) | GeoSLAM **ZEB GO** + CHCNAV i73 RTK | GeoSLAM Hub → RIEGL **RiSCAN PRO** (models, contours, sections). Earlier conventional map: Leica Disto D3a + Suunto → **Compass 5.01** → .dxf → **ZWCAD** | [ICS 2025 pp. 195-199](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| Ativo Ambiental for Vale (Peruaçu, PNCP_0262) | Leica **BLK2GO** (13 scans, 64.2 M points, 0.011 m mean error) | Cyclone REGISTER 360 → **Cyclone 3DR** (auto outer contour; **manual** vectorisation of drops and blocks) → **ZWCAD 2021** | [ICS 2025 pp. 264-268](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| Vale (published figures) | Leica BLK360 (static), GeoSLAM ZEB REVO; Leica DistoX310 for conventional | — | [Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315) |
| Conventional/academic groups | DistoX, BRIC5, TopoDroid; TOPGRU (free Brazilian software) | Survex, Compass, cSurvey, Therion + Illustrator, Corel, AutoCAD, MicroStation | [ICS 2025 pp. 190, 269](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf); [CECAV 2019 handbook ch. 4](https://web.archive.org/web/2024id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cecav/publicacoes/espeleologia_e_licenciamento_ambiental.pdf) |

Iron-ore caves make compass-and-clino surveys unreliable because the host rock is magnetic. This is a structural reason LiDAR is winning in exactly this segment ([Lima, ICS 2025 p. 195](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). "O método convencional está sendo rapidamente substituído … em empresas de consultoria ambiental e no setor mineral" ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315)).

Local hardware channel: CPE Tecnologia resells GeoSLAM, RIEGL and CHCNAV, and lists a used ZEB Revo kit at R$29,900 and a used GeoSLAM SLAM 100 at R$49,410 ([CPE](https://cpetecnologia.com.br/collections/laser-scanner)). This could be a reseller or partner route (untested).

---

## 4. Prices

**No public per-cave or per-metre price for espeleotopografia was found.** Mining-company contracts (Vale etc.) are private. What exists:

| Item | Value | Source |
|---|---|---|
| DNIT: speleological prospecting study, BR-381/MG km 422.4-453 (Lots 8A/8B), direct contract with dispute | R$47,125.90 (homologated), Apr 2026 | [PNCP 04892707002405/2026/24](https://pncp.gov.br/app/editais/04892707002405/2026/24) |
| DNIT: speleological studies for LI 001/2020 condition 13, BR-381/MG | R$47,632.70 (estimated), Feb 2026 | [PNCP 04892707002405/2026/10](https://pncp.gov.br/app/editais/04892707002405/2026/10) |
| Codevasf: speleological study along Jaíba irrigation canal (MG) | R$33,100.00 (homologated), Aug 2024 | [PNCP 00399857000126/2024/130](https://pncp.gov.br/app/editais/00399857000126/2024/130) |
| Carmo do Paranaíba (MG): speleological report for a municipal landfill | R$16,333.33, Oct 2024 | [PNCP 18602029000109/2024/109](https://pncp.gov.br/app/editais/18602029000109/2024/109) |
| SBE grants for prospecting + espeleotopografia (non-commercial) | max R$15,000 per project | [SBE Edital 02/2023](https://www.cavernas.org.br/ampliando-rotas-edital-sbe-02-2023/) |
| SINGEO-MG geologists' fee table: occasional consulting | 3.5 minimum wages per day (≈R$5,674/day at the 2026 minimum wage of R$1,621) | [SINGEO-MG table](http://singeomg.org.br/uploads/vue-uploads/tabela-de-honorarios-profissionais-de-geologia_1472739485.pdf); [Decreto 12.797/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12797.htm) |
| SINGEO-MG: "Mapeamento Espeleológico (p/hectare), até 40 horas" | 13.5 minimum wages (≈R$21,900) | same. *Uncertain: the table appears to date from 2016 (file timestamp) and is a union reference table, not market prices* |

These public jobs are small prospecting studies for roads, canals and landfills. They are not mining-grade 4C/5D mapping campaigns, and they do not reveal the unit cost of mapping.

**Day rates for speleologists: not found.** The only salary data point is a 2020 bio-speleology job at R$2,544.62/month ([CRBio-04](https://crbio04.gov.br/noticias/12-vagas-na-area-de-bioespeleologia-em-bh/)). Customer discovery must get real numbers: price per cave map, hours of drafting per cave, and seats.

---

## 5. Pain: is drafting from scans the bottleneck?

Field time collapses with SLAM. Office time does not, and no study has measured it.

- **Manso cave (Lima, Brandt/Underground Speleology), ICS 2025:** conventional survey took 20 h of field time (2015, 166 stations, 661 m of shots). ZEB GO took **4 h (−80%)** in 2022, with 7.79 M points. Area differed by 6.5% and volume by 10.9%. The conventional map's orientation was distorted by rock magnetism. Cost of the scanner is "ainda … um fator limitador" ([ICS 2025 Vol IV pp. 195-199](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). **Office and drafting time is not reported.**
- **Serra Norte N4WS_0072/0073 (FCCM + Vale), ICS 2025:** conventional BCRA 5D (2009) vs ZEB Revo (2023). Development differed by 30.59 m and 16.06 m, volume by 399.9 m³ and 279.74 m³. Conventional work "exige tempo", and the conclusion calls conventional topography "mais demorada e menos precisa". The scan still ends with manual map layout in AutoCAD. **No hour figures are given** ([ICS 2025 pp. 124-128](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)).
- **BLK2GO at Peruaçu (Ativo Ambiental + Vale), ICS 2025:** Cyclone 3DR traced the outer contour automatically, but "os desníveis e blocos exigiram um trabalho de identificação e **vetorização manual**". Speleothems could not be vectorised from the cloud and needed "marcação manual". The authors recommend field sketches to support drafting ([ICS 2025 pp. 264-268](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). **This is the clearest statement of the drafting gap our product fills.**
- **Carajás 60-cave comparison (Vale), Rev. Bras. Cartografia 2024:** field time went "de horas a dezenas de horas para minutos ou poucas horas". Cloud-to-surface processing took 1-5 h per cave in 3DReshaper before AutoCAD mapping. The laser volume was lower than the conventional one in 80% of caves ([Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)).
- **Review (Vale authors), Rev. Bras. Geomorfologia 2023:** 3D methods "consomem muito mais tempo de trabalho em escritório com o processamento e análise dos dados". Open problems include "o grande volume de dados das nuvens de pontos 3D" and "a complexidade dos software para processamento" ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315)).
- **Cost of detail (CECAV):** detailed maps need a high "investimento de recursos humanos e financeiros" ([CECAV 2019](https://web.archive.org/web/2024id_/https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/cecav/publicacoes/espeleologia_e_licenciamento_ambiental.pdf)).

**Gap to close in discovery:** no one has published office hours per cave for scan-to-map. The first thing to ask Ativo, Brandt or FCCM is: "For a typical 20-50 m iron cave scanned with ZEB/BLK2GO, how many analyst hours from cloud to signed 4C/5D sheet plus speleometrics?"

---

## 6. Barriers for a US startup

| Barrier | Evidence / note |
|---|---|
| **Language** | All regulations, the terms of reference and most papers are in Portuguese. Maps carry Portuguese legends and BCRA/UIS grade labels ([IS 08/2017](https://williamfreire.com.br/wp-content/uploads/2017/06/IS_08-2017_-_Cavidades.pdf)). The UI and outputs need PT-BR. |
| **Output conformance** | Deliverables must match state terms of reference (georeferenced, SIRGAS 2000/UTM, base zero, 250 m buffer map, shp/kml) and CANIE fields, and must be accepted by SEMAD/SEMAS/IBAMA/ICMBio reviewers ([IS 08/2017](https://williamfreire.com.br/wp-content/uploads/2017/06/IS_08-2017_-_Cavidades.pdf); [Cruz & Costa Neto](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)). There is no BCRA grade for LiDAR yet ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315)), so our output should report a defensible precision statement. |
| **Professional credentials** | Licensing studies require an **ART (Anotação de Responsabilidade Técnica)** from every responsible professional ([IS 08/2017 Anexo III](https://williamfreire.com.br/wp-content/uploads/2017/06/IS_08-2017_-_Cavidades.pdf)). Environmental consultants must hold IBAMA **CTF/AIDA** registration ([IBAMA](https://www.gov.br/ibama/pt-br/servicos/cadastros/ctf/ctf-aida)). A software vendor does not need these; a service provider signing maps would. **Sell software, not signed maps.** |
| **Local presence / sales** | The work clusters in Belo Horizonte and Nova Lima (Brandt, Ativo, Carste, GEODO, CLAM, Vale's speleology unit) plus Parauapebas (Brandt northern office) ([Brandt](https://brandt.com.br/estudos-espeleologicos/)). A Brazilian partner or reseller (for example a scanner dealer such as CPE) would help with invoicing and support. |
| **Data confidentiality** | Cave clouds are licensing data owned by the miner. Vale does release data to researchers under its control ("disponibilizado pela empresa Vale S.A.") ([Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)). Expect NDAs and a preference for local or on-prem processing, plus Vale supplier HSE requirements for anyone on site ([Vale supplier SSMA guide](https://www.fundovale.org/wp-content/uploads/2021/10/Guia_SSMA_para_Fornecedores_Vale-1.pdf)). A desktop tool that never uploads clouds removes most of this friction. |
| **Taxes on imported software** | Paying a foreign SaaS vendor carries withholding tax, PIS/COFINS-import and possibly CIDE, which some advisers estimate at up to ~48% on top of the price. The tax reform (IBS/CBS) will change this ([secondary source: Nexforce](https://nexforce.ai/blog/reforma-tributaria-custo-importacao-software); [Remessa Online](https://www.remessaonline.com.br/blog/pagamento-de-softwares-no-exterior/)). *Uncertain, needs a Brazilian tax adviser.* A local reseller could absorb it. |
| **Can software be sold to consultancies?** | **Yes.** They already pay for GeoSLAM Hub, Leica Cyclone REGISTER 360/3DR, 3DReshaper, RIEGL RiSCAN PRO, ZWCAD and AutoCAD ([ICS 2025](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf); [Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)). Our wedge is the step between those tools: cloud to cave-map vectors, sections and IN 2/2017 speleometrics. |
| **Regulatory churn** | The new decree has been announced but its publication is unverified; there is ADPF litigation; Lei 15.190/2025 is new (section 1.3). Mapping stays mandatory in every version so far. |

---

## 7. Consulting firms to approach

Ten, ranked by fit (SLAM already in use, Vale/iron-ore work, or cave focus):

| # | Firm | Base | Why it fits | URL |
|---|---|---|---|---|
| 1 | **Ativo Ambiental** | Belo Horizonte, MG | Scanned PNCP_0262 for Vale with a BLK2GO and published the manual-vectorisation pain. Clients: Vale, Usiminas, Centaurus Metals | [ativoambiental.com.br](https://www.ativoambiental.com.br/); [ICS 2025 p. 264](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf) |
| 2 | **Brandt Meio Ambiente** (speleology HUB) | Nova Lima, MG + **Parauapebas, PA** | ZEB GO + RTK LiDAR mapping (Manso). Clients: Vale, Samarco, Votorantim, CSN, Gerdau | [brandt.com.br/estudos-espeleologicos](https://brandt.com.br/estudos-espeleologicos/) |
| 3 | **Carste Ciência e Meio Ambiente** | Belo Horizonte, MG | "First company specialised in karst and caves" (2006). Maps at BCRA 4C and higher; 3D laser scanner | [carste.com.br/portfolio_item/cavernas](https://carste.com.br/portfolio_item/cavernas/) |
| 4 | **CLAM Meio Ambiente** | MG (works in PA) | Conventional or 3D espeleotopografia, relevance, compensation. Clients: Vale, Samarco, Anglo, Cemig, Petrobras | [clam.com.br/en/espeleologia](https://clam.com.br/en/espeleologia/) |
| 5 | **BioEspeleo** | Lavras, MG | Maps at BCRA 4C/5D + 3D laser scanner. Clients: Vale, Gerdau, Samarco, Votorantim, WSP | [bioespeleo.com.br](https://bioespeleo.com.br/) |
| 6 | **GeoHorizonte** | Montes Claros, MG | 3,700+ caves mapped. Builds its own tools (Geo CAV, Geo REPORT), so it is a buyer of workflow software | [geohorizonte.com.br](https://geohorizonte.com.br/) |
| 7 | **GEODO Meio Ambiente e Espeleologia** | Belo Horizonte, MG | Speleology-focused (since 2016): prospecting, topography, relevance. Client logos include Vale | [geodoconsultoria.com](https://en.geodoconsultoria.com/) |
| 8 | **Meneghin Consultoria** | Montes Claros, MG | "3D laser topography … BCRA Grade 5", IN 02/2017 relevance, blasting monitoring | [meneghin.com/espeleologia](https://www.meneghin.com/espeleologia) |
| 9 | **Relevo Consultoria Ambiental** | Brasília, DF | Cave topography by laser scanning, total station and SLAM; cadastro de cavidades | [relevo.eco.br/servicos.html](https://relevo.eco.br/servicos.html) |
| 10 | **Spelayon Consultoria** | MG (projects in Arcos, Congonhas, Rondônia) | Speleology-only consultancy: prospecting, detailed topography, relevance | [spelayonconsultoria.com/servicos](https://www.spelayonconsultoria.com/servicos) |

Also worth contacting:
- **Fundação Casa da Cultura de Marabá (FCCM)**, Marabá, PA. A research foundation, not a firm; it did the Serra Norte ZEB Revo work with Vale ([ICS 2025 p. 124](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)).
- **Underground Speleology LTDA**, Belo Horizonte (Thiago Lima). No website found.
- **Tetra Tech**, which did Vale's 2018 3D-scanner validation ([Fernandes et al. 2024](https://seer.ufu.br/index.php/revistabrasileiracartografia/article/view/71241)).
- **JPA Consultoria** ([jpaconsultoria.com.br](https://www.jpaconsultoria.com.br/empresa-espeleologia-mg.html)).
- **Buriti Socioambiental** ([buritisa.com.br](https://www.buritisa.com.br/index.php/estudos-espeleologicos)).

**Champion to cultivate at the client:** Vale's Gerência de Espeleologia e Tecnologia de Ferrosos (Nova Lima). These staff co-authored every Carajás scan paper cited here: Iuri Brandi, Ramon Araújo, Bruno Scherer, Airton Barata, Bruno Aguiar, Júlio Moreira ([Fernandes et al. 2023](https://rbgeomorfologia.org.br/rbg/article/view/2315); [ICS 2025](https://uis-speleo.org/wp-content/uploads/2025/09/19ICS_Proceedings_Vol-IV.pdf)).

---

## Open questions for customer discovery

1. Office hours per cave from SLAM cloud to a signed 4C/5D sheet, and who does it (a drafter or the speleologist).
2. What consultancies charge Vale per cave map, and whether mapping is billed per cave, per metre or per campaign.
3. Whether SEMAS-PA (Pará) has its own terms of reference with grade requirements. Not found; the election blackout blocked some state and federal sites.
4. Whether reviewers at SEMAD/FEAM, IBAMA or ICMBio would accept an auto-generated map labelled "BCRA XD" with a stated precision.
5. The final text of the 2026 cave decree, and whether it changes the classification attributes (area/volume) that make accuracy valuable.
