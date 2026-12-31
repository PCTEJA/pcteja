<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/orbit-dark.svg">
  <img src="assets/orbit-light.svg" width="100%" alt="Teja P C · Software engineer working on machine learning and data systems · UNT, Foot Locker and TCS">
</picture>

### I fix bugs that show up after you hit Stop.

Two of my favorite fixes keep a PowerShell terminal open after debugging and turn a microphone off when a call ends.

I'm **Teja Piepur Chakravarthi**, an MS student in computer science at the **University of North Texas**. During my **Foot Locker** internship, I removed redundant address checks at checkout, a change projected to save **nearly $200K** in API costs. Before that, I built document extraction and pension data pipelines at **TCS**.

[Portfolio](https://tejapc.com/) · [LinkedIn](https://www.linkedin.com/in/tejapc/) · [Google Scholar](https://scholar.google.com/citations?user=mZGqviAAAAAJ&hl=en) · [Email](mailto:pcteja2000@gmail.com)

## Open source

<!-- skyline:start -->
**[104 merged pull requests across 30 repositories](#profile-merges)** · Latest merge [**microsoft/vscode #351492**](https://github.com/microsoft/vscode/pull/351492)

<img src="profile/open-source-skyline.svg?v=55f9c5ec7fa0" width="100%" alt="104 merged pull requests across 30 repositories. One building per repository and one floor per merge. Latest merge in microsoft/vscode.">
<!-- skyline:end -->

### Contributing to

- **[Microsoft debugpy](https://github.com/microsoft/debugpy)** [![Microsoft debugpy stars](https://img.shields.io/github/stars/microsoft/debugpy?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/microsoft/debugpy/stargazers) — Restored terminal control after debugging so PowerShell on Unix could keep running. [#2096](https://github.com/microsoft/debugpy/pull/2096)
- **[Apache Airflow](https://github.com/apache/airflow)** [![Apache Airflow stars](https://img.shields.io/github/stars/apache/airflow?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/apache/airflow/stargazers) — Moved log uploads off the main loop to keep heartbeats running during a burst of completed triggers. [#77290](https://github.com/apache/airflow/pull/77290)
- **[vLLM](https://github.com/vllm-project/vllm)** [![vLLM stars](https://img.shields.io/github/stars/vllm-project/vllm?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/vllm-project/vllm/stargazers) — Preserved FP32 precision across GPUs, reducing peak relative error from 2.5% to 0.3% in the reported tests. [#70435](https://github.com/vllm-project/vllm/pull/70435)
- **[JAX](https://github.com/jax-ml/jax)** [![JAX stars](https://img.shields.io/github/stars/jax-ml/jax?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/jax-ml/jax/stargazers) — Preserved the correct batch axis when combining `vmap` and `checkpoint` on custom output types. [#43357](https://github.com/jax-ml/jax/pull/43357)
- **[Ruff](https://github.com/astral-sh/ruff)** [![Ruff stars](https://img.shields.io/github/stars/astral-sh/ruff?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/astral-sh/ruff/stargazers) — Stopped the linter from suggesting replacements that break `await` on async functions. [#31803](https://github.com/astral-sh/ruff/pull/31803)
- **[Ray](https://github.com/ray-project/ray)** [![Ray stars](https://img.shields.io/github/stars/ray-project/ray?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/ray-project/ray/stargazers) — Kept scheduling preferences intact when Ray Data combines consecutive projections. [#68790](https://github.com/ray-project/ray/pull/68790)
- **[ElevenLabs](https://github.com/elevenlabs/packages)** [![ElevenLabs stars](https://img.shields.io/github/stars/elevenlabs/packages?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/elevenlabs/packages/stargazers) — Released the microphone promptly when a call ended during an input device switch. [#1207](https://github.com/elevenlabs/packages/pull/1207)
- **[Apache PyIceberg](https://github.com/apache/iceberg-python)** [![Apache PyIceberg stars](https://img.shields.io/github/stars/apache/iceberg-python?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/apache/iceberg-python/stargazers) — Split large Arrow batches into target-sized files without copying the underlying data. [#4505](https://github.com/apache/iceberg-python/pull/4505)
- **[Microsoft TypeSpec](https://github.com/microsoft/typespec)** [![Microsoft TypeSpec stars](https://img.shields.io/github/stars/microsoft/typespec?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/microsoft/typespec/stargazers) — Escaped triple quotes in generated Python documentation so embedded examples could not break the client code. [#12780](https://github.com/microsoft/typespec/pull/12780)
- **[Apache Fineract](https://github.com/apache/fineract)** [![Apache Fineract stars](https://img.shields.io/github/stars/apache/fineract?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/apache/fineract/stargazers) — Switched account number format lookups to QueryDSL. [#7194](https://github.com/apache/fineract/pull/7194)

<!-- merges:start -->
<a name="profile-merges"></a>

<details>
<summary><b>104 merged pull requests across 30 repositories</b></summary>

- apache/airflow · [#77290](https://github.com/apache/airflow/pull/77290) · [#77376](https://github.com/apache/airflow/pull/77376) · [#77533](https://github.com/apache/airflow/pull/77533) · [#78065](https://github.com/apache/airflow/pull/78065)
- apache/beam · [#41556](https://github.com/apache/beam/pull/41556)
- apache/fineract · [#7194](https://github.com/apache/fineract/pull/7194) · [#7195](https://github.com/apache/fineract/pull/7195) · [#7316](https://github.com/apache/fineract/pull/7316) · [#7407](https://github.com/apache/fineract/pull/7407) · [#7408](https://github.com/apache/fineract/pull/7408) · [#7413](https://github.com/apache/fineract/pull/7413) · [#7427](https://github.com/apache/fineract/pull/7427) · [#7428](https://github.com/apache/fineract/pull/7428) · [#7507](https://github.com/apache/fineract/pull/7507)
- apache/iceberg-python · [#4498](https://github.com/apache/iceberg-python/pull/4498) · [#4505](https://github.com/apache/iceberg-python/pull/4505) · [#4710](https://github.com/apache/iceberg-python/pull/4710) · [#4815](https://github.com/apache/iceberg-python/pull/4815) · [#4827](https://github.com/apache/iceberg-python/pull/4827) · [#5075](https://github.com/apache/iceberg-python/pull/5075) · [#5127](https://github.com/apache/iceberg-python/pull/5127) · [#5140](https://github.com/apache/iceberg-python/pull/5140)
- astral-sh/ruff · [#31803](https://github.com/astral-sh/ruff/pull/31803) · [#31841](https://github.com/astral-sh/ruff/pull/31841) · [#31844](https://github.com/astral-sh/ruff/pull/31844)
- BerriAI/litellm · [#53769](https://github.com/BerriAI/litellm/pull/53769)
- cluely/unmodel · [#13](https://github.com/cluely/unmodel/pull/13)
- dagster-io/dagster · [#34557](https://github.com/dagster-io/dagster/pull/34557)
- elevenlabs/packages · [#1207](https://github.com/elevenlabs/packages/pull/1207) · [#1244](https://github.com/elevenlabs/packages/pull/1244)
- filecoin-project/lotus · [#14046](https://github.com/filecoin-project/lotus/pull/14046)
- getsentry/sentry-javascript · [#26798](https://github.com/getsentry/sentry-javascript/pull/26798)
- google-labs-code/stitch-skills · [#113](https://github.com/google-labs-code/stitch-skills/pull/113)
- googleapis/google-cloud-python · [#19474](https://github.com/googleapis/google-cloud-python/pull/19474) · [#19477](https://github.com/googleapis/google-cloud-python/pull/19477)
- headroomlabs-ai/headroom · [#4895](https://github.com/headroomlabs-ai/headroom/pull/4895) · [#4949](https://github.com/headroomlabs-ai/headroom/pull/4949)
- hummingbot/hummingbot · [#8587](https://github.com/hummingbot/hummingbot/pull/8587)
- jax-ml/jax · [#43357](https://github.com/jax-ml/jax/pull/43357)
- microsoft/debugpy · [#2096](https://github.com/microsoft/debugpy/pull/2096) · [#2106](https://github.com/microsoft/debugpy/pull/2106)
- microsoft/PyRIT · [#5199](https://github.com/microsoft/PyRIT/pull/5199) · [#5200](https://github.com/microsoft/PyRIT/pull/5200)
- microsoft/typespec · [#12780](https://github.com/microsoft/typespec/pull/12780)
- microsoft/vscode · [#351492](https://github.com/microsoft/vscode/pull/351492)
- microsoft/vscode-python-debugger · [#1145](https://github.com/microsoft/vscode-python-debugger/pull/1145) · [#1146](https://github.com/microsoft/vscode-python-debugger/pull/1146) · [#1147](https://github.com/microsoft/vscode-python-debugger/pull/1147) · [#1148](https://github.com/microsoft/vscode-python-debugger/pull/1148) · [#1149](https://github.com/microsoft/vscode-python-debugger/pull/1149) · [#1150](https://github.com/microsoft/vscode-python-debugger/pull/1150) · [#1172](https://github.com/microsoft/vscode-python-debugger/pull/1172)
- morluto/rea · [#19322](https://github.com/morluto/rea/pull/19322) · [#19323](https://github.com/morluto/rea/pull/19323) · [#19398](https://github.com/morluto/rea/pull/19398) · [#19401](https://github.com/morluto/rea/pull/19401) · [#19411](https://github.com/morluto/rea/pull/19411) · [#19528](https://github.com/morluto/rea/pull/19528) · [#19530](https://github.com/morluto/rea/pull/19530) · [#19834](https://github.com/morluto/rea/pull/19834) · [#19842](https://github.com/morluto/rea/pull/19842) · [#19843](https://github.com/morluto/rea/pull/19843) · [#19865](https://github.com/morluto/rea/pull/19865) · [#19866](https://github.com/morluto/rea/pull/19866) · [#19867](https://github.com/morluto/rea/pull/19867) · [#20363](https://github.com/morluto/rea/pull/20363) · [#20366](https://github.com/morluto/rea/pull/20366) · [#20368](https://github.com/morluto/rea/pull/20368) · [#20370](https://github.com/morluto/rea/pull/20370) · [#20371](https://github.com/morluto/rea/pull/20371) · [#21701](https://github.com/morluto/rea/pull/21701) · [#21702](https://github.com/morluto/rea/pull/21702) · [#21703](https://github.com/morluto/rea/pull/21703) · [#21705](https://github.com/morluto/rea/pull/21705) · [#21706](https://github.com/morluto/rea/pull/21706) · [#22080](https://github.com/morluto/rea/pull/22080) · [#22081](https://github.com/morluto/rea/pull/22081) · [#22082](https://github.com/morluto/rea/pull/22082) · [#22083](https://github.com/morluto/rea/pull/22083) · [#22085](https://github.com/morluto/rea/pull/22085) · [#23414](https://github.com/morluto/rea/pull/23414) · [#23415](https://github.com/morluto/rea/pull/23415) · [#23417](https://github.com/morluto/rea/pull/23417) · [#23418](https://github.com/morluto/rea/pull/23418) · [#23419](https://github.com/morluto/rea/pull/23419) · [#23420](https://github.com/morluto/rea/pull/23420) · [#23915](https://github.com/morluto/rea/pull/23915) · [#23916](https://github.com/morluto/rea/pull/23916) · [#23917](https://github.com/morluto/rea/pull/23917)
- npm/pacote · [#536](https://github.com/npm/pacote/pull/536)
- NVIDIA/AutoFA · [#38](https://github.com/NVIDIA/AutoFA/pull/38) · [#39](https://github.com/NVIDIA/AutoFA/pull/39) · [#55](https://github.com/NVIDIA/AutoFA/pull/55) · [#67](https://github.com/NVIDIA/AutoFA/pull/67) · [#68](https://github.com/NVIDIA/AutoFA/pull/68) · [#115](https://github.com/NVIDIA/AutoFA/pull/115)
- openclaw/openclaw · [#221793](https://github.com/openclaw/openclaw/pull/221793)
- python-ring-doorbell/python-ring-doorbell · [#566](https://github.com/python-ring-doorbell/python-ring-doorbell/pull/566) · [#567](https://github.com/python-ring-doorbell/python-ring-doorbell/pull/567)
- pytorch/pytorch · [#207131](https://github.com/pytorch/pytorch/pull/207131)
- ray-project/ray · [#68155](https://github.com/ray-project/ray/pull/68155) · [#68790](https://github.com/ray-project/ray/pull/68790)
- scipy/scipy · [#27215](https://github.com/scipy/scipy/pull/27215)
- vllm-project/vllm · [#70435](https://github.com/vllm-project/vllm/pull/70435)

PyTorch #207131 was closed after its changes [landed on main](https://github.com/pytorch/pytorch/commit/3102ecfed49b1b9f91ff8b67704b5cbb00045d22).

</details>
<!-- merges:end -->

### Building

- **[CachePerch](https://github.com/PCTEJA/CachePerch)** [![CachePerch stars](https://img.shields.io/github/stars/PCTEJA/CachePerch?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/PCTEJA/CachePerch/stargazers) — Run Qwen3 offline on a CPU. Both Linux builds completed a chat in a [1 GiB container](https://github.com/PCTEJA/CachePerch/blob/cacheperch/qwen3-cpu/docs/GITHUB-CPU-VALIDATION.md).
- **[PocketRoute Tiny](https://github.com/PCTEJA/PocketRoute-Tiny)** [![PocketRoute Tiny stars](https://img.shields.io/github/stars/PCTEJA/PocketRoute-Tiny?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/PCTEJA/PocketRoute-Tiny/stargazers) — A 4.4M-parameter model that decides when to suggest an intent and when to defer. [Read the study](https://github.com/PCTEJA/PocketRoute-Tiny/blob/main/RESEARCH.md).
- **[ZHUDDLE](https://github.com/PCTEJA/zhuddle-python)** [![ZHUDDLE stars](https://img.shields.io/github/stars/PCTEJA/zhuddle-python?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/PCTEJA/zhuddle-python/stargazers) — Learn Python through 56 coding missions with instant feedback and notebook exports. [Try a lesson](https://zhuddle.com/).
- **[Quiet Cuts](https://github.com/PCTEJA/quiet-cuts)** [![Quiet Cuts stars](https://img.shields.io/github/stars/PCTEJA/quiet-cuts?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/PCTEJA/quiet-cuts/stargazers) — Explore public layoff notices from California, New York, and Washington and trace each record to its source.
- **[Intro to MCP](https://github.com/PCTEJA/intro_to_mcp)** [![Intro to MCP stars](https://img.shields.io/github/stars/PCTEJA/intro_to_mcp?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/PCTEJA/intro_to_mcp/stargazers) — A hands-on introduction to how AI applications connect to tools and data through the Model Context Protocol.
- **[Solar Power Predictor](https://github.com/PCTEJA/SOLAR-POWER-PREDICTOR)** [![Solar Power Predictor stars](https://img.shields.io/github/stars/PCTEJA/SOLAR-POWER-PREDICTOR?style=flat&label=stars&color=ffce00&labelColor=484848)](https://github.com/PCTEJA/SOLAR-POWER-PREDICTOR/stargazers) — Forecast next-day solar generation from weather and meter readings. [Research paper](https://doi.org/10.1109/SIBIRCON48586.2019.8958063).

## Say hi

If you're hiring for a software engineering role or working on small models, Python tooling, or data infrastructure, I'd love to hear from you.

[**pcteja2000@gmail.com**](mailto:pcteja2000@gmail.com) · [LinkedIn](https://www.linkedin.com/in/tejapc/) · [Buy me a coffee](https://buymeacoffee.com/hanr)
