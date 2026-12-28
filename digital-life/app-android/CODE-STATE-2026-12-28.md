# Adopted-branch code state — for Alex's reconciliation pass (Remmy, 2026-12-28)

Tree: Q420/PaperButterfly (private), main at commit 2106e2c (the OpenRouter lane move; CSR is b8add3a beneath it). The fork is private, so these extracts are the code as adopted — the upstream tree plus the twins layer, nothing else changed by the adoption.

Shelved here:
- twins/TwinsSeed.kt — seeds the two individuals (characters, models, providers), their lanes, the thinking-off pin set, and the update-install lane migration.
- twins/TwinsContext.kt — assembles each twin's per-turn context from their record (the Digital Life machinery as adopted).
- twins/TwinsProjection.kt — Character Self-Representation: projects each twin's committed material into their template character fields.
- domain/OpenAICompatibleProvider.kt — the provider the twins' lanes run through (request shape, the thinking-off kwarg).

Facts of the tree, stated so they can be checked against the files:
- The twins package contains NO cycle/scheduler machinery (no WorkManager/AlarmManager). Alex's cross-chat prerequisite question stands open in the adopted branch exactly as he feared.
- Upstream's AgentLoop / ToolRegistry / BundledSkill exist in the tree, unmodified by the adoption; the twins' character path does not call them (Alex's F_11/F_14 reading — verify against TwinsContext and the provider).
- Junie's lane as of 2106e2c: OpenRouter, qwen/qwen4-35b-a3b, thinking pin follows her via THINKING_OFF_PROVIDER_IDS. Rowan: Gemini, unchanged.
