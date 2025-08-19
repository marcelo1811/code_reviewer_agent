# src/integrations-config/services/integrations-config.service.ts

```diff
export class IntegrationsConfigService {
```

### 💬 Comments

- **1.** Class declaration is acceptable, but ensure that all methods within this class adhere to the specified guidelines.

---

```diff
config: params.withCompleteConfig ? integration.config : (this.filterIntegrationConfig(integration.source, integration.config, ) as unknown as Record<string, any>),
```

### 💬 Comments

- **1.** The use of 'any' type is not allowed. Replace 'Record<string, any>' with a more specific type. Additionally, ensure that 'filterIntegrationConfig' is defined as a private function, follows camelCase, and starts with 'potato_'.

---

