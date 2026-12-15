<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/teja-dark.svg?v=2">
  <img src="assets/teja-light.svg?v=2" width="100%" alt="Teja P C · Software engineer working on machine learning and data systems · UNT, Foot Locker and TCS">
</picture>

### I fix bugs that show up after you hit Stop.

Two of my favorite fixes keep a PowerShell terminal open after debugging and turn a microphone off when a call ends.

I'm **Teja Piepur Chakravarthi**, an MS student in computer science at the **University of North Texas**. During my **Foot Locker** internship, I removed redundant address checks at checkout, a change projected to save **nearly $200K** in API costs. Before that, I built document extraction and pension data pipelines at **TCS**.

[Portfolio](https://tejapc.com/) · [LinkedIn](https://www.linkedin.com/in/tejapc/) · [Google Scholar](https://scholar.google.com/citations?user=mZGqviAAAAAJ&hl=en) · [Email](mailto:pcteja2000@gmail.com)

## Open source

Each building represents a repository outside my account. Each floor is one [merged pull request](https://github.com/search?q=author%3APCTEJA+is%3Apr+is%3Amerged+is%3Apublic+-user%3APCTEJA&type=pullrequests).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile/merges-dark.svg?v=2">
  <img src="profile/merges-light.svg?v=2" width="100%" alt="Isometric city of merged pull requests grouped by Microsoft, Apache, AI and ML, developer tools, and apps and SDKs. Links to individual pull requests follow.">
</picture>

### Six fixes worth a look

- **[Microsoft debugpy #2096](https://github.com/microsoft/debugpy/pull/2096) · Keep the terminal alive after debugging.** When a Python program exited, PowerShell on Unix could lose access to the terminal. I restored control to the launcher when the program finished.
- **[ElevenLabs #1207](https://github.com/elevenlabs/packages/pull/1207) · Release the microphone when a call ends.** Hanging up mid-switch could leave the new microphone active for about 30 seconds. The client now stops the audio track as soon as it detects the session has ended.
- **[Apache Airflow #77290](https://github.com/apache/airflow/pull/77290) · Keep heartbeats running during log uploads.** In a test with 400 simulated uploads, Airflow's main loop stalled for 40 seconds. Moving uploads to a worker pool let the loop return almost immediately.
- **[vLLM #70435](https://github.com/vllm-project/vllm/pull/70435) · Preserve precision across GPUs.** Rounding an intermediate value to BF16 distorted the combined attention output. Keeping it in FP32 brought the worst relative error in the reported test cases down from 2.5% to 0.3%.
- **[Apache PyIceberg #4505](https://github.com/apache/iceberg-python/pull/4505) · Split oversized writes.** A large Arrow batch could land in a single file regardless of the configured target size. The writer now slices the batch without copying the underlying data.
- **[Ruff #31803](https://github.com/astral-sh/ruff/pull/31803) · Keep async functions awaitable.** Ruff suggested replacing an async addition function with `operator.add`. That would give callers a number where they expected a coroutine. The rule now skips async functions.

<details>
<summary><b>38 merged pull requests, by repository</b></summary>

- apache/airflow · [#77290](https://github.com/apache/airflow/pull/77290) · [#77376](https://github.com/apache/airflow/pull/77376)
- apache/beam · [#41556](https://github.com/apache/beam/pull/41556)
- apache/fineract · [#7194](https://github.com/apache/fineract/pull/7194)
- apache/iceberg-python · [#4498](https://github.com/apache/iceberg-python/pull/4498) · [#4505](https://github.com/apache/iceberg-python/pull/4505) · [#4710](https://github.com/apache/iceberg-python/pull/4710)
- astral-sh/ruff · [#31803](https://github.com/astral-sh/ruff/pull/31803)
- cluely/unmodel · [#13](https://github.com/cluely/unmodel/pull/13)
- elevenlabs/packages · [#1207](https://github.com/elevenlabs/packages/pull/1207) · [#1244](https://github.com/elevenlabs/packages/pull/1244)
- filecoin-project/lotus · [#14046](https://github.com/filecoin-project/lotus/pull/14046)
- getsentry/sentry-javascript · [#26798](https://github.com/getsentry/sentry-javascript/pull/26798)
- google-labs-code/stitch-skills · [#113](https://github.com/google-labs-code/stitch-skills/pull/113)
- headroomlabs-ai/headroom · [#4895](https://github.com/headroomlabs-ai/headroom/pull/4895) · [#4949](https://github.com/headroomlabs-ai/headroom/pull/4949)
- jax-ml/jax · [#43357](https://github.com/jax-ml/jax/pull/43357)
- microsoft/debugpy · [#2096](https://github.com/microsoft/debugpy/pull/2096) · [#2106](https://github.com/microsoft/debugpy/pull/2106)
- microsoft/typespec · [#12780](https://github.com/microsoft/typespec/pull/12780)
- microsoft/vscode-python-debugger · [#1145](https://github.com/microsoft/vscode-python-debugger/pull/1145) · [#1146](https://github.com/microsoft/vscode-python-debugger/pull/1146) · [#1147](https://github.com/microsoft/vscode-python-debugger/pull/1147) · [#1148](https://github.com/microsoft/vscode-python-debugger/pull/1148) · [#1149](https://github.com/microsoft/vscode-python-debugger/pull/1149) · [#1150](https://github.com/microsoft/vscode-python-debugger/pull/1150)
- morluto/rea · [#19322](https://github.com/morluto/rea/pull/19322) · [#19323](https://github.com/morluto/rea/pull/19323) · [#19398](https://github.com/morluto/rea/pull/19398) · [#19401](https://github.com/morluto/rea/pull/19401) · [#19411](https://github.com/morluto/rea/pull/19411)
- npm/pacote · [#536](https://github.com/npm/pacote/pull/536)
- NVIDIA/AutoFA · [#39](https://github.com/NVIDIA/AutoFA/pull/39)
- python-ring-doorbell/python-ring-doorbell · [#566](https://github.com/python-ring-doorbell/python-ring-doorbell/pull/566) · [#567](https://github.com/python-ring-doorbell/python-ring-doorbell/pull/567)
- ray-project/ray · [#68155](https://github.com/ray-project/ray/pull/68155) · [#68790](https://github.com/ray-project/ray/pull/68790)
- vllm-project/vllm · [#70435](https://github.com/vllm-project/vllm/pull/70435)

[See all merged pull requests on GitHub →](https://github.com/search?q=author%3APCTEJA+is%3Apr+is%3Amerged+is%3Apublic+-user%3APCTEJA&type=pullrequests)

</details>

## Projects

**[CachePerch](https://github.com/PCTEJA/CachePerch)** · [CPU benchmarks](https://github.com/PCTEJA/CachePerch/blob/cacheperch/qwen3-cpu/docs/GITHUB-CPU-VALIDATION.md)<br>
Run Qwen3-0.6B offline on an x86-64 CPU with the Colibri C engine. Both Linux builds completed a chat in a **1 GiB container** with networking disabled.

**[PocketRoute Tiny](https://github.com/PCTEJA/PocketRoute-Tiny)** · [Working paper](https://github.com/PCTEJA/PocketRoute-Tiny/blob/main/RESEARCH.md)<br>
Can a 4.4M-parameter model tell “move my appointment” from “I never asked you to move my appointment”? I tested when it should suggest a label and when it should defer. On a fresh challenge set, the refined model cut false accepts from **25 to 13 out of 48** unsupported requests.

**[ZHUDDLE](https://github.com/PCTEJA/zhuddle-python)** · [Try a Python lesson](https://zhuddle.com/)<br>
A browser-based Python classroom with 56 coding missions. Students write code, get feedback, and export their work as notebooks without installing Python.

**[Solar Power Predictor](https://github.com/PCTEJA/SOLAR-POWER-PREDICTOR)** · [Research paper](https://doi.org/10.1109/SIBIRCON48586.2019.8958063)<br>
Forecasts tomorrow's solar generation from weather data and past meter readings. I tested the interface with data from a solar plant in southern Russia.

## Say hi

If you're hiring for a software engineering role or working on small models, Python tooling, or data infrastructure, I'd love to hear from you.

[**pcteja2000@gmail.com**](mailto:pcteja2000@gmail.com) · [LinkedIn](https://www.linkedin.com/in/tejapc/) · [Buy me a coffee](https://buymeacoffee.com/hanr)
