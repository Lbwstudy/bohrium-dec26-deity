# Non-Destructive Deduplication Safety Rules
1. Never mutate `/input`.
2. Never merge two files solely by filename similarity without SHA-256 confirmation.
