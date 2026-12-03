# My skills

## Find Product Ideas

[Find Product Ideas](skills/find-product-ideas/SKILL.md) helps you decide what to build by checking customer complaints, existing tools, and workarounds. It recommends one small product and a way to test demand.

### Install

From your project folder, run this command and choose your agent (for example, Codex or Claude Code).

```sh
npx skills add gautamkumar1/my-skills --skill find-product-ideas
```

### Use

Ask your agent: “What micro-tool should I build for small law firms? Check existing tools and suggest one way to test demand.”

In another AI chat, attach or paste [SKILL.md](skills/find-product-ideas/SKILL.md) and ask it to follow the instructions. Enable web search for current market research, or give it customer interviews to work from.

## Microtool Discovery

Use this skill to find a free web tool people search for on Google. Start with a niche, a keyword list, or an existing tool you want to check.

### Install

Run this from your project folder and choose your agent when prompted.

```sh
npx skills add gautamkumar1/my-skills --skill microtool-discovery
```

For a chat app without skill support, attach [SKILL.md](skills/microtool-discovery/SKILL.md) and the three files in [references/](skills/microtool-discovery/references). Enable web search for current Google results. If you have an SEO export with search volume or competitor traffic, attach it too.

### Use

**Start with a niche**

> Use microtool-discovery to find a free, no-signup tool for industrial machinery manufacturers in the UK. Find the keywords first, then group them by what people want to do. Run the nine checks on the strongest ideas.

**Start with a keyword list**

> Use microtool-discovery on the attached keyword CSV. Group the keywords by task. Show which searches need an interactive tool, what the user would enter, and what result they would get. Validate the best candidates.

**Check an existing tool**

> Use microtool-discovery to audit [tool URL] for US searches. Find its keyword group, run the nine checks, and show the evidence behind your verdict.

Each candidate gets a verdict. **BUILD** means all nine checks passed. **REJECT** means at least one failed. **INVESTIGATE** means no check failed, but some evidence is missing or only partly supports the idea.

## Product Behavior

[Product Behavior](skills/product-behavior/SKILL.md) turns a product goal into simple rules and pass/fail checks. It picks only the patterns that fit and skips them when none are needed.

### Install

From your project folder, run this command with GitHub access to this private repo:

```sh
npx skills add gautamkumar1/my-skills --skill product-behavior
```

### Use

> Use product-behavior to make this settings page easier to use. Give me ideas only, in simple English, and a check for each idea.

In a chat without skill support, attach [SKILL.md](skills/product-behavior/SKILL.md) and the [pattern guide](skills/product-behavior/references/patterns.md).
