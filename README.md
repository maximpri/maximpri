<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/workbench-dark.svg">
    <img src="assets/workbench-light.svg" width="100%" alt="Maxim Priezjev · A vintage computer overlooking the Toronto skyline across Lake Ontario">
  </picture>
</p>

<p align="center">
  <strong>Senior Director, Cloud Platform Engineering at Kinaxis</strong> &nbsp;·&nbsp; Toronto,&nbsp;Canada &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/maximpriezjev/">LinkedIn</a>
</p>

I write **Rust tools for local AI**. I wanted to see what was slowing down the model on my Mac Studio, so I [built mlxtop](https://www.linkedin.com/posts/maximpriezjev_a-top-for-local-llms-on-your-mac-ive-activity-7504045817205272576-7uJZ) with my own coding agent, Duet. That agent is now **Declass**.

## [<img align="absmiddle" width="54" src="assets/mlxtop.svg" alt="">mlxtop](https://github.com/maximpri/mlxtop) &nbsp;[<img align="absmiddle" src="assets/mlxtop-release.svg" alt="Latest mlxtop release">](https://github.com/maximpri/mlxtop/releases/latest)

**Why is the first token taking so long?** See queued requests, GPU load and memory pressure alongside tokens per second. Press&nbsp;<kbd>b</kbd> to rank bottlenecks by time lost and see a fix for each one.

[Five-session demo](https://github.com/maximpri/mlxtop/blob/v3.9.1/assets/demo/mlxtop-demo.gif) · [Engines](https://github.com/maximpri/mlxtop#supported-inference-engines) · [Install](https://github.com/maximpri/mlxtop#install)

```sh
brew install \
  maximpri/tap/mlxtop
mlxtop
```

## [<img align="absmiddle" width="54" src="assets/declass.svg" alt="">Declass](https://github.com/maximpri/declass) &nbsp;[<img align="absmiddle" src="assets/declass-release.svg" alt="Latest Declass release">](https://github.com/maximpri/declass/releases/latest)

**What did my coding agent send to the cloud?** Working in finance taught me to check. A local model reads files you mark private while a cloud model edits code. The Privacy panel shows each outgoing request and what Declass filtered out.

[Billing demo](https://github.com/maximpri/declass/blob/v0.5.0/docs/assets/demo/declass-demo.gif) · [Privacy test](https://github.com/maximpri/declass/blob/v0.5.0/docs/evidence/recorder-billing-2026-10-06/README.md) · [Install](https://github.com/maximpri/declass#install)

## More tools

[<img align="absmiddle" width="38" src="assets/router.svg" alt="">**AdGuard on MikroTik**](https://github.com/maximpri/mikrotik-adguardhome) installs AdGuard Home or Pi-hole on RouterOS and rolls back failed upgrades.

[<img align="absmiddle" width="38" src="assets/resets.svg" alt="">**CodexResets**](https://github.com/maximpri/CodexResets) forecasts when you’ll hit a Codex limit and whether a banked reset will save you time.

[<img align="absmiddle" width="38" src="assets/keyboard.svg" alt="">**win2mac-remap**](https://github.com/maximpri/win2mac-remap) maps Win to Option and Alt to Command on the Windows keyboard you choose.

## Writing on LinkedIn

- 2026 · [Can two coding models cost less?](https://www.linkedin.com/pulse/duet-coding-agent-cut-model-costs-35-benchmarked-maxim-priezjev-6ycnc)
- 2024 · [Why every company needs an SRE](https://www.linkedin.com/pulse/why-every-company-needs-sre-maxim-priezjev-ujisc)
