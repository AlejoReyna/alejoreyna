<p align="center">
  <a href="https://alexisrs.dev">
    <img src="assets/payments-night-signals-coral.svg" width="100%" alt="AI agents, cloud and payments. USDC and USDT symbols alongside a payment card, a payment API, a webhook and an MXNB coin." />
  </a>
</p>

<img align="left" src="assets/alexis.webp" width="240" alt="Illustration of Alexis holding a coffee mug and a laptop with stickers, facing right" />

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/name-dark.svg" /><img src="assets/name-light.svg" width="300" alt="Alexis Reyna" /></picture></p>
<p align="center">
  <strong>Full-stack developer · LLMs, RAG, evals and cloud infrastructure</strong><br>
  Monterrey, Mexico
</p>
<p align="center">
  <a href="https://alexisrs.dev"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-124A45?style=for-the-badge" /></a>
  <a href="https://www.linkedin.com/in/alexis-alberto-reyna-s%C3%A1nchez-6953102b4"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0969BD?style=for-the-badge" /></a>
</p>
<p align="center">
  <a href="https://www.credly.com/badges/a58ebe0a-da77-4ffe-8499-3d46b84b2059"><img src="assets/aws/ai-practitioner.png" width="92" alt="AWS Certified AI Practitioner" title="AWS Certified AI Practitioner" /></a>
  <a href="https://aws.amazon.com/certification/certified-cloud-practitioner/"><img src="assets/aws/cloud-practitioner.png" width="92" alt="AWS Certified Cloud Practitioner" title="AWS Certified Cloud Practitioner" /></a>
</p>
<p>I build AI agents in Python and write TypeScript tools that connect assistants to real data. My projects range from a virtual world on a Raspberry Pi to an LLM API that runs on cloud GPUs and accepts payments in Mexican pesos.</p>
<p align="center">
<a href="#how-i-build-and-evaluate-ai-agents"><img src="assets/apps/ai-projects.svg" width="110" alt="AI Projects" title="AI Penguins: LangGraph agents, RAG and LLM evals" /></a>
<a href="https://www.clabe402.xyz/"><img src="assets/apps/clabe402.svg" width="110" alt="Clabe402" title="Clabe402: an LLM API on cloud GPUs, paid in Mexican pesos" /></a>
<a href="https://www.cards402.xyz/"><img src="assets/apps/cards402.svg" width="110" alt="Cards 402" title="Cards 402: Shopify gift cards issued in batches, with an MCP server" /></a>
</p>

<br clear="left" />

## How I build and evaluate AI agents

- **Agents and RAG** · In [AI Penguins](https://github.com/AlejoReyna/AIPenguins), I use LangGraph to decide when a character needs to look something up. If a player asks the barista what’s on the menu, [a LangChain retriever](https://github.com/AlejoReyna/AIPenguins/blob/main/docs/bots-rag.md) uses local multilingual embeddings to find the relevant passage before the LLM replies.
- **LLM evals** · I built a [Python evaluation suite](https://github.com/AlejoReyna/AIPenguins/blob/main/evals/deepeval_rag.py) with DeepEval and G-Eval to test retrieval and answer quality separately. In one of [56 synthetic cases in Spanish](https://github.com/AlejoReyna/AIPenguins/blob/main/docs/bots-rag-eval.md), the barista quoted 30 coins for a free cappuccino when the right context never reached the model.
- **MCP servers** · I’ve built three with the official MCP SDKs. [siase-mcp](https://github.com/AlejoReyna/siase-mcp) ([TypeScript](https://github.com/AlejoReyna/siase-mcp/blob/main/src/server.ts)) gives assistants read-only access to schedules and grades through the [Oh My SIASE!](https://github.com/AlejoReyna/siaseButWithMods) browser extension, so UANL students can ask when their next class starts. In [Cards 402](https://github.com/AlejoReyna/CARDS402) (Python), Claude or ChatGPT can design a gift card, check its contrast, quote a batch and charge it with CoDi. In [ArtisanalBrew](https://github.com/AlejoReyna/ArtisanalBrew) (TypeScript), AI agents search a coffee catalog and pay for tools with x402 and test USDC.

## Cloud infrastructure and payments

- **[Clabe402](https://github.com/AlejoReyna/CLABE402)** · I run the web app and API on AWS Lightsail and serve Gemma on an on-demand GPU in Google Cloud Run. Users top up with CoDi and use the [web chat](https://www.clabe402.xyz/chat/) or connect a coding assistant to the [OpenAI-compatible API](https://docs.clabe402.xyz/).
- **[Cards 402](https://github.com/AlejoReyna/CARDS402)** · I use AWS CDK to define the infrastructure for issuing Shopify gift cards in batches. Lambda verifies signed payment notifications and DynamoDB tracks each batch so a retry won’t issue the same cards twice.
- **[Inverater](https://www.inverater.com/)** · I built payment flows for Stripe and SPEI bank transfers, helped migrate services from Rails to Go, and cut monthly hosting costs by **57.5%** when I moved the platform from AWS to a VPS.

## 🏆 Selected highlights

- **Plebes DAO** received a **$5,000 developer grant** from the DFINITY Foundation. I built the deposit flow that brought the minimum deposit down from $80 to $5.
- **ETH Mérida** · Our team won **bronze** with [mpBot](https://github.com/AlejoReyna/mpBOT), a Telegram bot we built in 48 hours for Meta Pool staking and DeFi questions.
- **Base Onchain Summer** · I worked on [Birdlypay](https://github.com/AlejoReyna/Birdlypay), a way to request crypto payments with a shareable link.

## Languages and tools

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,cs,go,ruby,py,solidity" alt="TypeScript, C#, Go, Ruby, Python and Solidity" width="246" />
  <img src="https://skillicons.dev/icons?i=dotnet,rails,vue,react,nextjs,postgres" alt=".NET, Rails, Vue, React, Next.js and PostgreSQL" width="246" />
  <img src="https://skillicons.dev/icons?i=aws,gcp,docker,kubernetes,linux,githubactions" alt="AWS, Google Cloud, Docker, Kubernetes, Linux and GitHub Actions" width="246" />
</p>

## GitHub activity

<p align="center">
  <img src="assets/activity.svg" alt="Daily GitHub contributions over the past 30 days, with the busiest day in green" width="100%" />
</p>

## Get in touch

I’d love to compare notes on evaluating LLMs, building tools for agents or running AI workloads on a budget. You can reach me on [LinkedIn](https://www.linkedin.com/in/alexis-alberto-reyna-s%C3%A1nchez-6953102b4) or explore more of my work at [alexisrs.dev](https://alexisrs.dev).

*También me puedes escribir en español.*

<sub>Illustration by <a href="https://x.com/jayivee">@jayivee</a>.</sub>
