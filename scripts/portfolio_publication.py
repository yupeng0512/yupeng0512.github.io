#!/usr/bin/env python3
"""Publication rules for the pinned personal-card snapshot."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


EXCLUDED_NOTE_SLUGS = frozenset(
    {
        "ai-native-ad-frontend-spec-skill-conductor-pipeline",
        "rock-kingdom-world-ai-efficiency-knowledge-tools-eval",
        "vibeflow-governed-ai-rd-harness",
        "agent-skill-eval-tperf-practice",
        "agentic-rag-grpo-training-with-verl",
        "multi-agent-reconciliation-harness-cross-validation",
    }
)

HIDDEN_PROJECT_SLUGS = frozenset(
    {
        "Quantify-Binance-Test",
        "TrendRadar",
        "agents",
        "agentstudio-study",
        "ai-agents-prompts",
        "ai-landing-research",
        "ai-video-matrix",
        "alpha-radar",
        "archerpyu-pages-mcp",
        "cursor-skills",
        "fantasy-shooter",
        "follow-builders-intel",
        "infohunter-client",
        "learning-notes",
        "market-radar-automation",
        "mcp-gateway",
        "mcp_excalidraw",
        "next-ai-draw-io",
        "openclaw-playbook",
        "ops-dashboard",
        "pine-quant-lab",
        "pinme-mcp",
        "qinyuanqiao-miniprogram",
        "saas-landing",
        "slidev-remotion-lab",
        "stagehand-lab",
        "trade-radar",
        "trading-learning",
        "trading-system",
        "truthsocial-trump-monitor",
        "voice-agui-client",
        "wechat-moments-ops",
        "yinglit-ev",
    }
)

LOCAL_SKILL_ALIASES = {
    "command-skill-creator": "command-creator",
    "tech-review": "tech-review",
}

HREF_ATTRIBUTE = re.compile(r'href="([^"]*)"')
LOCAL_SKILL_DIRECTORY = re.compile(
    r"(?:^|/)(?:\.cursor|\.codebuddy)/skills/([^/?#]+)/?"
)


PUBLIC_NOTE_FILENAME_TO_SLUG = {
    '2025-01-05-fzf-command-line-fuzzy-finder.md': 'fzf-command-line-fuzzy-finder',
    '2025-12-29-claude-code-guide.md': 'claude-code-guide',
    '2025-12-29-clean-code-python.md': 'clean-code-python',
    '2025-12-29-python-design-patterns.md': 'python-design-patterns',
    '2026-01-02-ui-ux-pro-max-skill.md': 'ui-ux-pro-max-skill',
    '2026-01-04-agentic-patterns.md': 'agentic-patterns',
    '2026-01-04-anthropic-advanced-tool-use.md': 'anthropic-advanced-tool-use',
    '2026-01-04-askuserquestion-socratic-method.md': 'askuserquestion-socratic-method',
    '2026-01-04-awesome-llm-apps.md': 'awesome-llm-apps',
    '2026-01-04-boris-claude-code-tips.md': 'boris-claude-code-tips',
    '2026-01-04-celery-task-scheduling-design.md': 'celery-task-scheduling-design',
    '2026-01-04-github-projects-batch.md': 'github-projects-batch',
    '2026-01-04-prompt-engineering.md': 'prompt-engineering',
    '2026-01-04-slidev-guide.md': 'slidev-guide',
    '2026-01-04-superwhisper-voice-to-text.md': 'superwhisper-voice-to-text',
    '2026-01-04-vibe-coding-methodology.md': 'vibe-coding-methodology',
    '2026-01-05-ai-browser-automation-evolution.md': 'ai-browser-automation-evolution',
    '2026-01-05-mcp-architecture.md': 'mcp-architecture',
    '2026-01-05-mcp-server-client-concepts.md': 'mcp-server-client-concepts',
    '2026-01-05-vibe-kanban-ai-agent-manager.md': 'vibe-kanban-ai-agent-manager',
    '2026-01-06-antv-infographic-deep-dive.md': 'antv-infographic-deep-dive',
    '2026-01-06-dlcm-dynamic-large-concept-models.md': 'dlcm-dynamic-large-concept-models',
    '2026-01-06-feishu-lark-mcp-integration.md': 'feishu-lark-mcp-integration',
    '2026-01-06-google-a2ui-agent-ui-protocol.md': 'google-a2ui-agent-ui-protocol',
    '2026-01-06-google-cloud-agent-trends-2026.md': 'google-cloud-agent-trends-2026',
    '2026-01-06-metr-ai-capability-research.md': 'metr-ai-capability-research',
    '2026-01-06-oh-my-opencode-multi-model-agent.md': 'oh-my-opencode-multi-model-agent',
    '2026-01-06-privilege-lost-book-notes.md': 'privilege-lost-book-notes',
    '2026-01-06-rag-retrieval-augmented-generation.md': 'rag-retrieval-augmented-generation',
    '2026-01-06-remotion-react-video-framework.md': 'remotion-react-video-framework',
    '2026-01-06-simon-willison-2025-year-in-llms.md': 'simon-willison-2025-year-in-llms',
    '2026-01-07-agentic-design-patterns-guide.md': 'agentic-design-patterns-guide',
    '2026-01-07-antigravity-app-development-case-study.md': 'antigravity-app-development-case-study',
    '2026-01-09-agent-skills-context-engineering.md': 'agent-skills-context-engineering',
    '2026-01-09-browser-use-ai-browser-automation.md': 'browser-use-ai-browser-automation',
    '2026-01-09-deeptutor-ai-learning-assistant.md': 'deeptutor-ai-learning-assistant',
    '2026-01-09-mirothinker-search-agent.md': 'mirothinker-search-agent',
    '2026-01-09-nvidia-nemotron-speech-asr.md': 'nvidia-nemotron-speech-asr',
    '2026-01-09-openbb-open-finance-platform.md': 'openbb-open-finance-platform',
    '2026-01-11-rss-app-vs-rss-com.md': 'rss-app-vs-rss-com',
    '2026-01-14-2025-ai-tech-review.md': '2025-ai-tech-review',
    '2026-01-14-ai-agent-eval-guide.md': 'ai-agent-eval-guide',
    '2026-01-16-agentcpm-explore-4b-agent.md': 'agentcpm-explore-4b-agent',
    '2026-01-16-agentic-memory-unified-ltm-stm.md': 'agentic-memory-unified-ltm-stm',
    '2026-01-16-agi-next-summit-tsinghua.md': 'agi-next-summit-tsinghua',
    '2026-01-16-chrome-devtools-mcp.md': 'chrome-devtools-mcp',
    '2026-01-16-claude-code-simplifier.md': 'claude-code-simplifier',
    '2026-01-16-claude-scientific-skills.md': 'claude-scientific-skills',
    '2026-01-16-cursor-multi-agent-coordination.md': 'cursor-multi-agent-coordination',
    '2026-01-16-memos-lightweight-notes.md': 'memos-lightweight-notes',
    '2026-01-16-notebooklm-py-automation.md': 'notebooklm-py-automation',
    '2026-01-16-novasr-audio-super-resolution.md': 'novasr-audio-super-resolution',
    '2026-01-16-opencode-terminal-ai-agent.md': 'opencode-terminal-ai-agent',
    '2026-01-16-ralph-claude-code-automation.md': 'ralph-claude-code-automation',
    '2026-01-16-superpowers-claude-code-skills.md': 'superpowers-claude-code-skills',
    '2026-01-16-ui-tars-desktop.md': 'ui-tars-desktop',
    '2026-01-16-vibe-kanban-multi-agent-orchestration.md': 'vibe-kanban-multi-agent-orchestration',
    '2026-01-16-wechat-article-exporter.md': 'wechat-article-exporter',
    '2026-01-16-wechatsync-article-sync-assistant.md': 'wechatsync-article-sync-assistant',
    '2026-01-17-anthropic-agent-evals.md': 'anthropic-agent-evals',
    '2026-01-17-claude-agent-sdk-guide.md': 'claude-agent-sdk-guide',
    '2026-01-17-claude-mem-analysis.md': 'claude-mem-analysis',
    '2026-01-17-memvid-ai-memory.md': 'memvid-ai-memory',
    '2026-01-17-open-responses-api.md': 'open-responses-api',
    '2026-01-17-quarkdown-markdown-typesetting.md': 'quarkdown-markdown-typesetting',
    '2026-01-17-quest-self-evolving-agent.md': 'quest-self-evolving-agent',
    '2026-01-17-voquill-voice-to-text.md': 'voquill-voice-to-text',
    '2026-01-17-web-check-analysis.md': 'web-check-analysis',
    '2026-01-19-addy-osmani-next-two-years.md': 'addy-osmani-next-two-years',
    '2026-01-19-ai-dialogue-paradigm-shift.md': 'ai-dialogue-paradigm-shift',
    '2026-01-19-ai-ui-generation-comparison.md': 'ai-ui-generation-comparison',
    '2026-01-19-aigc-video-creation-tools.md': 'aigc-video-creation-tools',
    '2026-01-19-cc-switch-config-manager.md': 'cc-switch-config-manager',
    '2026-01-19-json-render-ai-ui-generation.md': 'json-render-ai-ui-generation',
    '2026-01-19-o-researcher-oppo-open-deep-research.md': 'o-researcher-oppo-open-deep-research',
    '2026-01-19-octocodingbench-process-evaluation.md': 'octocodingbench-process-evaluation',
    '2026-01-19-pixverse-r1-realtime-world-model.md': 'pixverse-r1-realtime-world-model',
    '2026-01-19-translategemma-google-open-translation.md': 'translategemma-google-open-translation',
    '2026-01-20-claude-cowork-knowledge-bases.md': 'claude-cowork-knowledge-bases',
    '2026-01-20-frontend-design-skill.md': 'frontend-design-skill',
    '2026-01-20-llm-api-pricing-rules.md': 'llm-api-pricing-rules',
    '2026-01-20-planning-with-files-skill.md': 'planning-with-files-skill',
    '2026-01-20-rube-composio-ai-action-layer.md': 'rube-composio-ai-action-layer',
    '2026-01-20-skills-installer-cli.md': 'skills-installer-cli',
    '2026-01-22-57-prompt-frameworks-taxonomy.md': '57-prompt-frameworks-taxonomy',
    '2026-01-22-acp-agent-client-protocol-spec.md': 'acp-agent-client-protocol-spec',
    '2026-01-22-ai-ide-extension-mechanisms-comparison.md': 'ai-ide-extension-mechanisms-comparison',
    '2026-01-22-dan-koe-reinvent-life-in-one-day.md': 'dan-koe-reinvent-life-in-one-day',
    '2026-01-22-demis-hassabis-davos-interview.md': 'demis-hassabis-davos-interview',
    '2026-01-22-github-to-skill-methodology.md': 'github-to-skill-methodology',
    '2026-01-22-gitingest-repo-to-llm-context.md': 'gitingest-repo-to-llm-context',
    '2026-01-22-memos-ai-memory-operating-system.md': 'memos-ai-memory-operating-system',
    '2026-01-22-prompt-repetition-improves-non-reasoning-llms.md': 'prompt-repetition-improves-non-reasoning-llms',
    '2026-01-22-skill-lookup-mcp-discovery.md': 'skill-lookup-mcp-discovery',
    '2026-01-22-skill-seekers-automated-skill-generator.md': 'skill-seekers-automated-skill-generator',
    '2026-01-22-typeless-voice-dictation.md': 'typeless-voice-dictation',
    '2026-01-24-happy-coder-mobile-ai-coding-assistant.md': 'happy-coder-mobile-ai-coding-assistant',
    '2026-01-24-humanizer-zh-remove-ai-writing-traces.md': 'humanizer-zh-remove-ai-writing-traces',
    '2026-01-24-sony-tv-exit-japan-display-decline.md': 'sony-tv-exit-japan-display-decline',
    '2026-01-25-agentcpm-explore-4b-sota-agent.md': 'agentcpm-explore-4b-sota-agent',
    '2026-01-25-ai-trend-publish-deep-dive.md': 'ai-trend-publish-deep-dive',
    '2026-01-25-anthropic-building-agents-with-skills.md': 'anthropic-building-agents-with-skills',
    '2026-01-25-boris-interview-one-man-army.md': 'boris-interview-one-man-army',
    '2026-01-25-claude-code-10b-arr-phenomenon.md': 'claude-code-10b-arr-phenomenon',
    '2026-01-25-everything-claude-code-efficiency-guide.md': 'everything-claude-code-efficiency-guide',
    '2026-01-25-feishu-to-wechat-chrome-extension.md': 'feishu-to-wechat-chrome-extension',
    '2026-01-25-openai-google-ai-product-insights.md': 'openai-google-ai-product-insights',
    '2026-01-25-remotion-skill-ai-video-generation.md': 'remotion-skill-ai-video-generation',
    '2026-01-25-skill-from-masters-trinity-skill-generator.md': 'skill-from-masters-trinity-skill-generator',
    '2026-01-25-videocut-skills-ai-video-editing.md': 'videocut-skills-ai-video-editing',
    '2026-01-26-clawdbot-personal-ai-assistant.md': 'clawdbot-personal-ai-assistant',
    '2026-01-26-dongxu-vibe-engineering-practice-2026.md': 'dongxu-vibe-engineering-practice-2026',
    '2026-01-26-jina-reader-llm-friendly-web-content.md': 'jina-reader-llm-friendly-web-content',
    '2026-01-26-product-tri-ownership-beyond-super-individual.md': 'product-tri-ownership-beyond-super-individual',
    '2026-01-28-agentstudio-local-ai-agent-workspace-deep-analysis.md': 'agentstudio-local-ai-agent-workspace-deep-analysis',
    '2026-01-29-anthropic-building-effective-agents.md': 'anthropic-building-effective-agents',
    '2026-01-29-anthropic-effective-context-engineering.md': 'anthropic-effective-context-engineering',
    '2026-01-29-anthropic-long-running-agents-harness.md': 'anthropic-long-running-agents-harness',
    '2026-01-29-anthropic-writing-effective-tools-for-agents.md': 'anthropic-writing-effective-tools-for-agents',
    '2026-01-29-manus-context-engineering-for-ai-agents.md': 'manus-context-engineering-for-ai-agents',
    '2026-02-03-skill-from-masters-三条路径方法论.md': 'skill-from-masters-三条路径方法论',
    '2026-02-04-rss-to-feishu-solution.md': 'rss-to-feishu-solution',
    '2026-02-05-agent-swarm-research.md': 'agent-swarm-research',
    '2026-02-05-openclaw-6-practical-tips.md': 'openclaw-6-practical-tips',
    '2026-02-05-pathways-google-ml-system.md': 'pathways-google-ml-system',
    '2026-02-07-agent-skills-open-format-specification.md': 'agent-skills-open-format-specification',
    '2026-02-07-soul-md-ai-identity-document.md': 'soul-md-ai-identity-document',
    '2026-02-15-tmux-terminal-multiplexer.md': 'tmux-terminal-multiplexer',
    '2026-02-15-voidzero-unified-js-toolchain.md': 'voidzero-unified-js-toolchain',
    '2026-02-21-human-system-optimization.md': 'human-system-optimization',
    '2026-02-26-evomap-ai-self-evolution-infrastructure.md': 'evomap-ai-self-evolution-infrastructure',
    '2026-02-27-skillsbench-benchmarking-agent-skills.md': 'skillsbench-benchmarking-agent-skills',
    '2026-03-02-ai-native-side-projects-kelvin.md': 'ai-native-side-projects-kelvin',
    '2026-03-02-claude-import-memory-digital-sovereignty.md': 'claude-import-memory-digital-sovereignty',
    '2026-03-02-openclaw-codex-dual-layer-agent-system.md': 'openclaw-codex-dual-layer-agent-system',
    '2026-03-03-im-second-spring-agent-openness-spectrum.md': 'im-second-spring-agent-openness-spectrum',
    '2026-03-04-noizai-skills-voice-for-ai-agent.md': 'noizai-skills-voice-for-ai-agent',
    '2026-03-04-openclaw-vibe-coding-toy-monetization.md': 'openclaw-vibe-coding-toy-monetization',
    '2026-03-05-moos-personal-knowledge-hub.md': 'moos-personal-knowledge-hub',
    '2026-03-06-gpt54-native-computer-control-openclaw.md': 'gpt54-native-computer-control-openclaw',
    '2026-03-06-openclaw-stock-analysis-agent.md': 'openclaw-stock-analysis-agent',
    '2026-03-09-pua-debugging-motivator.md': 'pua-debugging-motivator',
    '2026-03-10-openclaw-wechat.md': 'openclaw-wechat',
    '2026-03-11-7wan-lines-ai-coding-5-tips.md': '7wan-lines-ai-coding-5-tips',
    '2026-03-11-dapr-v117-release.md': 'dapr-v117-release',
    '2026-03-18-harness-engineering-practice-autonomous-repair-pipeline.md': 'harness-engineering-practice-autonomous-repair-pipeline',
    '2026-03-26-deer-flow-super-agent-harness.md': 'deer-flow-super-agent-harness',
    '2026-03-26-promptfoo-llm-evals-red-teaming.md': 'promptfoo-llm-evals-red-teaming',
    '2026-03-26-prompts-chat-open-context-asset-network.md': 'prompts-chat-open-context-asset-network',
    '2026-03-28-cat-wu-product-management-ai-exponential.md': 'cat-wu-product-management-ai-exponential',
    '2026-03-30-pretext-dom-free-text-layout.md': 'pretext-dom-free-text-layout',
    '2026-03-31-davinci-magihuman-single-stream-avatar-foundation-model.md': 'davinci-magihuman-single-stream-avatar-foundation-model',
    '2026-03-31-learn-claude-source-source-reading-map.md': 'learn-claude-source-source-reading-map',
    '2026-04-01-smartperfetto-harnessed-agent-for-perfetto-trace-analysis.md': 'smartperfetto-harnessed-agent-for-perfetto-trace-analysis',
    '2026-04-02-auto-research-ams-auto-test-skill.md': 'auto-research-ams-auto-test-skill',
    '2026-04-05-happycapy-agent-native-computer-ai-native-organization.md': 'happycapy-agent-native-computer-ai-native-organization',
    '2026-04-06-anthropic-harnessing-claudes-intelligence.md': 'anthropic-harnessing-claudes-intelligence',
    '2026-04-06-karpathy-local-ai-knowledge-base-filesystem-schema-workflow.md': 'karpathy-local-ai-knowledge-base-filesystem-schema-workflow',
    '2026-04-07-awesome-design-md-design-system-for-coding-agents.md': 'awesome-design-md-design-system-for-coding-agents',
    '2026-04-07-claude-usage-limit-token-governance-habits.md': 'claude-usage-limit-token-governance-habits',
    '2026-04-07-khazix-writer-human-first-creative-skill.md': 'khazix-writer-human-first-creative-skill',
    '2026-04-10-mempalace-harness-engineering-ai-team-memory.md': 'mempalace-harness-engineering-ai-team-memory',
    '2026-04-10-seedance-video-prompt-patterns.md': 'seedance-video-prompt-patterns',
    '2026-04-15-gbrain-compiled-truth-timeline-second-brain.md': 'gbrain-compiled-truth-timeline-second-brain',
    '2026-04-15-gsd-get-shit-done-context-rot-workflow.md': 'gsd-get-shit-done-context-rot-workflow',
    '2026-04-16-seedance-ai-short-film-sop.md': 'seedance-ai-short-film-sop',
    '2026-04-16-software-engineering-3-digital-employees.md': 'software-engineering-3-digital-employees',
    '2026-05-08-glm5-coding-agent-serving-scaling-pain.md': 'glm5-coding-agent-serving-scaling-pain',
    '2026-05-08-hatch-pet-skill-engineering.md': 'hatch-pet-skill-engineering',
    '2026-05-08-stable-pagination-cursor-offset.md': 'stable-pagination-cursor-offset',
    '2026-05-09-gpt2-inference-typescript-tensor-pipeline.md': 'gpt2-inference-typescript-tensor-pipeline',
    '2026-05-09-mirage-unified-vfs-agent-data-plane.md': 'mirage-unified-vfs-agent-data-plane',
    '2026-05-10-ai-browser-content-ops-pipeline.md': 'ai-browser-content-ops-pipeline',
    '2026-05-10-ai-company-shape-organizational-moat.md': 'ai-company-shape-organizational-moat',
    '2026-05-12-autoresearch-autonomous-agent-development-loop.md': 'autoresearch-autonomous-agent-development-loop',
    '2026-05-12-feishu-cli-agent-work-operating-system.md': 'feishu-cli-agent-work-operating-system',
    '2026-05-14-tencentdb-agent-memory-context-offload-mermaid-canvas.md': 'tencentdb-agent-memory-context-offload-mermaid-canvas',
    '2026-05-15-skillfactory-eval-driven-skill-production.md': 'skillfactory-eval-driven-skill-production',
    '2026-05-17-attention-harness-multi-agent-foreground-control-plane.md': 'attention-harness-multi-agent-foreground-control-plane',
    '2026-05-18-llm-observability-3-quality-eval-trace.md': 'llm-observability-3-quality-eval-trace',
    '2026-05-19-matt-pocock-skills-engineering-workflows.md': 'matt-pocock-skills-engineering-workflows',
    '2026-05-20-ad-agent-production-engineering-case.md': 'ad-agent-production-engineering-case',
    '2026-05-20-ai-practice-24h-worker-goal-driven.md': 'ai-practice-24h-worker-goal-driven',
    '2026-05-20-context-layer-trust-layer-ai-entertainment-circle.md': 'context-layer-trust-layer-ai-entertainment-circle',
    '2026-05-20-google-io-2026-agentic-gemini-era.md': 'google-io-2026-agentic-gemini-era',
    '2026-05-20-scripted-skill-token-saving-workflow.md': 'scripted-skill-token-saving-workflow',
    '2026-05-21-ai-infra-math-to-kernel-optimization.md': 'ai-infra-math-to-kernel-optimization',
    '2026-05-22-tilert-inference-speed-scaling-law.md': 'tilert-inference-speed-scaling-law',
    '2026-05-24-continuous-latent-dlm-cola-elf.md': 'continuous-latent-dlm-cola-elf',
    '2026-05-25-claude-md-context-budget-rules.md': 'claude-md-context-budget-rules',
    '2026-05-27-chao-go-sync-perf-go-expert-skills.md': 'chao-go-sync-perf-go-expert-skills',
    '2026-05-28-agent-harness-engineering-survey-etclovg.md': 'agent-harness-engineering-survey-etclovg',
    '2026-05-28-claude-code-self-healing-hooks-codex-harness.md': 'claude-code-self-healing-hooks-codex-harness',
    '2026-05-28-telos-token-savings-prefix-cache-protocol.md': 'telos-token-savings-prefix-cache-protocol',
    '2026-05-29-skillopt-self-evolving-agent-skills.md': 'skillopt-self-evolving-agent-skills',
    '2026-05-31-codex-frontend-design-engineering.md': 'codex-frontend-design-engineering',
    '2026-05-31-hermes-agent-vs-openclaw-agent-harness.md': 'hermes-agent-vs-openclaw-agent-harness',
    '2026-06-01-ai-native-organization-center.md': 'ai-native-organization-center',
    '2026-06-02-garden-skills-creative-production-line.md': 'garden-skills-creative-production-line',
    '2026-06-03-adhd-parallel-divergent-ideation-agent.md': 'adhd-parallel-divergent-ideation-agent',
    '2026-06-03-claude-code-ai-native-engineering-org-principles.md': 'claude-code-ai-native-engineering-org-principles',
    '2026-06-03-self-improving-agent-papers-survey.md': 'self-improving-agent-papers-survey',
    '2026-06-06-prompt-long-tail-bayesian-prefix-cache.md': 'prompt-long-tail-bayesian-prefix-cache',
    '2026-06-08-anthropic-claude-code-skills-internal-lessons.md': 'anthropic-claude-code-skills-internal-lessons',
    '2026-06-09-agent-harness-context-compaction-survey.md': 'agent-harness-context-compaction-survey',
    '2026-06-09-agent-harness-memory-design-survey.md': 'agent-harness-memory-design-survey',
    '2026-06-14-agent-harness-subagent-survey.md': 'agent-harness-subagent-survey',
    '2026-06-14-databricks-omnigent-meta-harness.md': 'databricks-omnigent-meta-harness',
    '2026-06-16-fable5-claude-code-agent-native-workflows.md': 'fable5-claude-code-agent-native-workflows',
    '2026-06-16-open-knowledge-format-okf-agent-knowledge-interchange.md': 'open-knowledge-format-okf-agent-knowledge-interchange',
    '2026-06-20-ai-native-organization-amdahl-parallel-agent-network.md': 'ai-native-organization-amdahl-parallel-agent-network',
    '2026-06-21-claude-code-steering-context-injection.md': 'claude-code-steering-context-injection',
    '2026-06-21-industrial-skill-self-evolution-infra.md': 'industrial-skill-self-evolution-infra',
    '2026-06-22-deli-autoresearch-skill-long-horizon-agent-protocol.md': 'deli-autoresearch-skill-long-horizon-agent-protocol',
    '2026-06-22-understand-anything-codebase-knowledge-graph.md': 'understand-anything-codebase-knowledge-graph',
    '2026-06-23-fastclaw-cloud-native-agent-runtime.md': 'fastclaw-cloud-native-agent-runtime',
    '2026-06-24-dspy-programming-not-prompting-lm-programs.md': 'dspy-programming-not-prompting-lm-programs',
    '2026-06-25-enterprise-knowledge-base-agentic-rag-graphrag.md': 'enterprise-knowledge-base-agentic-rag-graphrag',
    '2026-06-26-feifei-li-spatial-intelligence-world-models.md': 'feifei-li-spatial-intelligence-world-models',
    '2026-06-27-opik-llm-observability-evaluation-platform.md': 'opik-llm-observability-evaluation-platform',
    '2026-06-28-fable5-model-revenue-token-bifurcation.md': 'fable5-model-revenue-token-bifurcation',
    '2026-06-30-game-designer-growth-liao-lei-interview.md': 'game-designer-growth-liao-lei-interview',
    '2026-06-30-tw93-github-product-engineering-open-source.md': 'tw93-github-product-engineering-open-source',
    '2026-07-03-agent-evaluation-system-badcase-rca-feedback-loop.md': 'agent-evaluation-system-badcase-rca-feedback-loop',
    '2026-07-05-agentscope-production-agent-runtime.md': 'agentscope-production-agent-runtime',
    '2026-07-05-google-anthropic-compute-model-architecture-economics.md': 'google-anthropic-compute-model-architecture-economics',
    '2026-07-05-loop-engineering-quant-trading-self-evolving-agent.md': 'loop-engineering-quant-trading-self-evolving-agent',
    '2026-07-05-tencent-docs-ai-data-layer-agentic-rag.md': 'tencent-docs-ai-data-layer-agentic-rag',
    '2026-07-07-ai-driven-release-engineering-a1-cli-cicd.md': 'ai-driven-release-engineering-a1-cli-cicd',
    '2026-07-07-claude-j-space-global-workspace.md': 'claude-j-space-global-workspace',
    '2026-07-07-context-harness-engineering-agent-context-workbuddy-codebuddy.md': 'context-harness-engineering-agent-context-workbuddy-codebuddy',
    '2026-07-07-kuaishou-ai-rd-digital-employee-platform-global-efficiency.md': 'kuaishou-ai-rd-digital-employee-platform-global-efficiency',
    '2026-07-07-sysperf-expert-linux-performance-skill.md': 'sysperf-expert-linux-performance-skill',
    '2026-07-08-trust-doesnt-live-in-code-review-agent-native-trust.md': 'trust-doesnt-live-in-code-review-agent-native-trust',
    '2026-07-09-ponyai-physical-ai-virtual-driving-school-ai-driven-ai.md': 'ponyai-physical-ai-virtual-driving-school-ai-driven-ai',
    '2026-07-12-openai-prompting-chat-work-codex-task-contract.md': 'openai-prompting-chat-work-codex-task-contract',
    '2026-07-14-outcome-engineering-ai-value-production.md': 'outcome-engineering-ai-value-production',
    '2026-07-14-smlr-streaming-multi-lane-reasoner-monitoring.md': 'smlr-streaming-multi-lane-reasoner-monitoring',
    '2026-07-15-hy3-preview-h20-inference-optimization.md': 'hy3-preview-h20-inference-optimization',
    '2026-07-21-matt-pocock-skills-vs-superpowers-judgment-control.md': 'matt-pocock-skills-vs-superpowers-judgment-control',
}


def is_omitted_unpublished_asset(relative_path: str) -> bool:
    """Unreferenced assets for notes that are excluded from the public site."""

    normalized = relative_path.replace("\\", "/")
    return normalized.startswith("notes-assets/") and any(
        slug in normalized for slug in EXCLUDED_NOTE_SLUGS
    )


def unpublished_route(relative_path: str) -> str | None:
    """Return a stable reason when a path is a removed note or project route."""

    normalized = relative_path.replace("\\", "/")
    for slug in EXCLUDED_NOTE_SLUGS:
        if (
            normalized == f"notes/{slug}"
            or normalized.startswith(f"notes/{slug}/")
            or normalized == f"blog/{slug}"
            or normalized.startswith(f"blog/{slug}/")
            or is_omitted_unpublished_asset(normalized)
            and slug in normalized
        ):
            return f"excluded note route: {slug}"
    for slug in HIDDEN_PROJECT_SLUGS:
        if normalized == f"projects/{slug}" or normalized.startswith(f"projects/{slug}/"):
            return f"hidden project route: {slug}"
    return None


def repair_public_href(href: str) -> str:
    """Retarget note and local-skill links that the static build left unresolved."""

    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:", "//")):
        return href

    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc:
        return href

    suffix = ""
    if parsed.query:
        suffix += f"?{parsed.query}"
    if parsed.fragment:
        suffix += f"#{parsed.fragment}"

    path = unquote(parsed.path)
    filename = Path(path).name
    if filename.endswith(".md"):
        slug = PUBLIC_NOTE_FILENAME_TO_SLUG.get(filename)
        if slug and slug not in EXCLUDED_NOTE_SLUGS:
            return f"/blog/{slug}/{suffix}"
        return f"/blog/{suffix}"

    skill_match = LOCAL_SKILL_DIRECTORY.search(path)
    if skill_match:
        alias = LOCAL_SKILL_ALIASES.get(skill_match.group(1))
        if alias:
            return f"/skills/{alias}/{suffix}"
        return f"/skills/{suffix}"
    return href


def repair_html(content: bytes) -> bytes:
    """Rewrite unresolved public-note and local-skill hrefs in HTML bytes."""

    try:
        text = content.decode("utf-8")
    except UnicodeError:
        return content

    def replace(match: re.Match[str]) -> str:
        href = match.group(1)
        repaired = repair_public_href(href)
        if repaired == href:
            return match.group(0)
        return f'href="{repaired}"'

    repaired_text = HREF_ATTRIBUTE.sub(replace, text)
    if repaired_text == text:
        return content
    return repaired_text.encode("utf-8")
