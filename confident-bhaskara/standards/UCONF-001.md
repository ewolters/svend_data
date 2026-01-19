⟡ **UCONF-001: UI CONFIGURATION STANDARD**

**Version:** 1.0
**Status:** DRAFT
**Date:** 2025-11-29
**Author:** Claude (Systems Architect)
**Compliance:**
- UIX-001 ≥ 1.1 (User Interface Specification)
- UIX-002 ≥ 1.0 (Component Library)
- DOC-001 ≥ 3.0 (Documentation Structure)
- DOC-002 ≥ 1.1 (Cross-Reference Patterns)
- CONFIG-001 ≥ 1.0 (Configuration Management)
- SEC-001 ≥ 1.0 (Security Architecture)
**Machine-Readable:** UCONF-001.yaml
**Related Standards:**
- UIX-001 ≥ 1.1 (Design System - Color Palette, Layout)
- UIX-002 ≥ 1.0 (Component Library - Tokens, Templates)
- MCONF-001 ≥ 2.2 (Model Configuration)
- ECONF-001 ≥ 2.2 (Event Configuration)

---

## **1. SCOPE AND PURPOSE**

### **1.1 Purpose**

<!-- begin: informative -->

UCONF-001 defines the **UI Configuration Standard** for Synara—providing runtime configuration patterns for theming, layout preferences, cognitive context, and tenant-specific customization.

<!-- end: informative -->

<!-- begin: normative -->

This standard establishes:
- **Theme configuration** for Life Aquatic palette customization (§4)
- **Layout configuration** for panel sizes and responsive behavior (§5)
- **Cognitive context** configuration for module defaults (§6)
- **Tenant overrides** for multi-tenant theming (§7)
- **User preferences** for personal UI settings (§8)

**Core Principle:**

> Configuration enables flexibility without code changes. All UI behavior is data-driven.

<!-- end: normative -->

### **1.2 Scope**

**Applies to:**
- All UI theming and styling configuration
- Layout preferences and panel sizing
- Cognitive context defaults
- Tenant-specific branding
- User preference storage

**Does NOT apply to:**
- Component implementation (see UIX-002)
- Design system values (see UIX-001)
- Backend configuration (see CONFIG-001)

---

## **2. NORMATIVE REFERENCES**

### **2.1 Synara Standards**

<!-- table: compliance-mapping -->
| Standard | Section | Requirement | UCONF-001 Implementation |
|----------|---------|-------------|--------------------------|
| **UIX-001** | §11.1 | Life Aquatic Palette | Theme config (§4.1) |
| **UIX-001** | §11.4 | Cognitive Context | Context defaults (§6) |
| **UIX-002** | §5 | CSS Tokens | Token overrides (§4.2) |
| **CONFIG-001** | §4 | Config Structure | YAML schema (§3) |
| **SEC-001** | §3.1.2 | Tenant Isolation | Tenant config (§7) |

---

## **3. CONFIGURATION SCHEMA**

### **3.1 Root Configuration**

<!-- code: yaml | standard: UCONF-001 §3.1 -->
```yaml
# UCONF-001 Root Schema
# @standard UCONF-001 §3.1
# @version 1.0

uiconfig:
  version: "1.0"
  theme: <ThemeConfig>
  layout: <LayoutConfig>
  cognitive: <CognitiveConfig>
  accessibility: <AccessibilityConfig>
  tenant_overrides: <TenantOverrides>
  user_preferences: <UserPreferences>
```

### **3.2 Type Definitions**

<!-- code: typescript | standard: UCONF-001 §3.2 -->
```typescript
/**
 * UI Configuration Types
 * @standard UCONF-001 §3.2
 */
interface UIConfig {
  version: string;
  theme: ThemeConfig;
  layout: LayoutConfig;
  cognitive: CognitiveConfig;
  accessibility: AccessibilityConfig;
  tenant_overrides?: TenantOverrides;
  user_preferences?: UserPreferences;
}

interface ThemeConfig {
  name: string;
  base: 'life-aquatic' | 'custom';
  colors: ColorConfig;
  typography: TypographyConfig;
  spacing: SpacingConfig;
  shadows: ShadowConfig;
}

interface LayoutConfig {
  panels: PanelLayoutConfig;
  breakpoints: BreakpointConfig;
  navigation: NavigationConfig;
}

interface CognitiveConfig {
  defaultContext: 'see' | 'understand' | 'decide' | 'act';
  moduleDefaults: Record<string, CognitiveContext>;
  transitionDuration: number;
  announceChanges: boolean;
}

interface AccessibilityConfig {
  reducedMotion: 'system' | 'always' | 'never';
  highContrast: boolean;
  focusIndicators: 'default' | 'enhanced';
  fontSize: 'normal' | 'large' | 'extra-large';
}
```

---

## **4. THEME CONFIGURATION**

### **4.1 Life Aquatic Theme**

<!-- code: yaml | standard: UCONF-001 §4.1 -->
```yaml
# Life Aquatic Theme Configuration
# @standard UCONF-001 §4.1
# @see UIX-001 §11.1

theme:
  name: "Life Aquatic"
  base: "life-aquatic"

  colors:
    # Primary Blues
    primary:
      zissou-blue: "#1E4D6B"
      belafonte-blue: "#2C5F7C"
      aquatic-blue: "#5B9BD5"
      deep-ocean: "#0D3B4C"

    # Neutrals
    neutral:
      slate: "#2C2F33"
      storm-gray: "#6B7280"
      fog: "#9CA3AF"
      sand: "#C9A879"
      bone-white: "#FAFAF7"
      paper: "#F3F4F6"

    # Indicators
    indicator:
      red: "#C1392B"
      yellow: "#E9C46A"
      green: "#2A9D8F"
      orange: "#E76F51"

    # Cognitive Context
    context:
      see: "{{colors.primary.aquatic-blue}}"
      understand: "{{colors.primary.belafonte-blue}}"
      decide: "{{colors.neutral.sand}}"
      act: "{{colors.primary.zissou-blue}}"

    # Semantic Aliases
    semantic:
      background: "{{colors.neutral.bone-white}}"
      surface: "#FFFFFF"
      text-primary: "{{colors.neutral.slate}}"
      text-secondary: "{{colors.neutral.storm-gray}}"
      border: "{{colors.neutral.storm-gray}}"
      focus: "{{colors.primary.aquatic-blue}}"
      success: "{{colors.indicator.green}}"
      warning: "{{colors.indicator.yellow}}"
      error: "{{colors.indicator.red}}"
```

### **4.2 Token Overrides**

<!-- code: yaml | standard: UCONF-001 §4.2 -->
```yaml
# CSS Token Overrides
# @standard UCONF-001 §4.2
# @see UIX-002 §5

token_overrides:
  # Override specific tokens
  --color-primary: "{{colors.primary.zissou-blue}}"
  --color-primary-hover: "#163A52"
  --color-primary-active: "#0F2839"

  # Computed tokens (auto-generated from colors)
  computed:
    - pattern: "--color-{name}-rgb"
      transform: "hexToRgb"
    - pattern: "--color-{name}-hover"
      transform: "darken(10%)"
    - pattern: "--color-{name}-active"
      transform: "darken(20%)"
    - pattern: "--color-{name}-light"
      transform: "rgba({rgb}, 0.1)"
```

### **4.3 Typography Configuration**

<!-- code: yaml | standard: UCONF-001 §4.3 -->
```yaml
# Typography Configuration
# @standard UCONF-001 §4.3
# @see UIX-001 §11.2

typography:
  fonts:
    ui:
      family: "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
      weights: [400, 500, 700]
    mono:
      family: "'Roboto Mono', 'Fira Code', 'Consolas', monospace"
      weights: [400, 500]

  scale:
    xs: "12px"
    sm: "14px"
    md: "16px"
    lg: "20px"
    xl: "24px"

  line_heights:
    tight: 1.25
    normal: 1.5
    relaxed: 1.75
```

---

## **5. LAYOUT CONFIGURATION**

### **5.1 Panel Layout**

<!-- code: yaml | standard: UCONF-001 §5.1 -->
```yaml
# Panel Layout Configuration
# @standard UCONF-001 §5.1
# @see UIX-001 §7 Module Canvas

layout:
  panels:
    left:
      default_width: 280
      min_width: 200
      max_width: 400
      collapsible: true
      default_collapsed: false

    center:
      min_width: 600
      flex: true

    right:
      default_width: 360
      min_width: 280
      max_width: 480
      collapsible: true
      default_collapsed: false

  header:
    height: 56
    sticky: true

  navigation:
    rail_width: 240
    rail_width_collapsed: 80
    mobile_breakpoint: 768
```

### **5.2 Breakpoints**

<!-- code: yaml | standard: UCONF-001 §5.2 -->
```yaml
# Responsive Breakpoints
# @standard UCONF-001 §5.2
# @see UIX-001 §18

breakpoints:
  mobile:
    max: 767
    layout: "single-panel"
    navigation: "hamburger"

  tablet:
    min: 768
    max: 1199
    layout: "two-panel"
    navigation: "collapsed-rail"
    inspector: "modal"

  desktop:
    min: 1200
    layout: "three-panel"
    navigation: "full-rail"
    inspector: "inline"
```

---

## **6. COGNITIVE CONTEXT CONFIGURATION**

### **6.1 Context Defaults**

<!-- code: yaml | standard: UCONF-001 §6.1 -->
```yaml
# Cognitive Context Configuration
# @standard UCONF-001 §6.1
# @see UIX-001 §11.4

cognitive:
  default_context: "see"

  module_defaults:
    dashboard: "see"
    strategy: "see"
    qms: "understand"
    capa: "understand"
    kaizen: "act"
    rca: "understand"
    cognition: "understand"
    tasks: "act"
    evidence: "see"
    ctg: "see"
    governance: "decide"
    admin: "act"

  transitions:
    duration_ms: 200
    easing: "ease-in-out"
    announce_to_screen_reader: true

  indicators:
    show_mode_label: true
    show_accent_bar: true
    accent_bar_width: 4
```

### **6.2 Context-Aware Components**

<!-- code: yaml | standard: UCONF-001 §6.2 -->
```yaml
# Context-Aware Component Behavior
# @standard UCONF-001 §6.2

context_components:
  button:
    variant_context_uses_accent: true

  module_header:
    show_context_indicator: true
    indicator_position: "left"

  navigation:
    highlight_with_context_color: true
    show_context_dot: true

  inspector:
    adapt_sections_to_context: true
    default_expanded:
      see: ["timeline", "metrics", "raw-data"]
      understand: ["evidence", "related-items", "ctg-preview"]
      decide: ["governance-status", "risk-score", "approval-history"]
      act: ["actions", "assigned-tasks", "audit-trail"]
```

---

## **7. TENANT CONFIGURATION**

### **7.1 Tenant Overrides**

<!-- code: yaml | standard: UCONF-001 §7.1 -->
```yaml
# Tenant-Specific Overrides
# @standard UCONF-001 §7.1
# @see SEC-001 §3.1.2

tenant_overrides:
  # Tenant ID → Config Overrides
  "tenant-uuid-example":
    theme:
      name: "Custom Tenant Theme"
      colors:
        primary:
          # Override primary blue with tenant brand color
          zissou-blue: "#2E5090"
        semantic:
          # Maintain Life Aquatic feel with custom accent
          focus: "#2E5090"

    branding:
      logo_url: "/tenants/example/logo.svg"
      favicon_url: "/tenants/example/favicon.ico"
      app_name: "Custom QMS"

    features:
      # Feature flags for tenant
      enable_dark_mode: false
      enable_custom_navigation: true
```

### **7.2 Tenant Resolution**

<!-- code: typescript | standard: UCONF-001 §7.2 -->
```typescript
/**
 * Tenant Configuration Resolution
 * @standard UCONF-001 §7.2
 */
interface TenantConfigResolver {
  /** Base configuration */
  base: UIConfig;

  /** Tenant-specific overrides */
  tenantOverrides: Record<string, Partial<UIConfig>>;

  /** Resolve configuration for tenant */
  resolve(tenantId: string): UIConfig;
}

function resolveTenantConfig(
  baseConfig: UIConfig,
  tenantId: string,
  overrides: Record<string, Partial<UIConfig>>
): UIConfig {
  const tenantOverride = overrides[tenantId];
  if (!tenantOverride) {
    return baseConfig;
  }

  // Deep merge base config with tenant overrides
  return deepMerge(baseConfig, tenantOverride);
}
```

---

## **8. USER PREFERENCES**

### **8.1 User Preference Schema**

<!-- code: yaml | standard: UCONF-001 §8.1 -->
```yaml
# User Preference Configuration
# @standard UCONF-001 §8.1

user_preferences:
  # Stored per-user in localStorage
  storage_key: "synara_user_prefs"

  defaults:
    theme_mode: "light"
    sidebar_collapsed: false
    panel_widths:
      left: 280
      right: 360
    keyboard_shortcuts_enabled: true
    animations_enabled: true
    font_size: "normal"

  allowed_overrides:
    - "theme_mode"
    - "sidebar_collapsed"
    - "panel_widths"
    - "keyboard_shortcuts_enabled"
    - "animations_enabled"
    - "font_size"
```

### **8.2 Preference Persistence**

<!-- code: typescript | standard: UCONF-001 §8.2 -->
```typescript
/**
 * User Preference Hook
 * @standard UCONF-001 §8.2
 */
interface UserPreferences {
  themeMode: 'light' | 'dark' | 'system';
  sidebarCollapsed: boolean;
  panelWidths: { left: number; right: number };
  keyboardShortcutsEnabled: boolean;
  animationsEnabled: boolean;
  fontSize: 'normal' | 'large' | 'extra-large';
}

function useUserPreferences() {
  const STORAGE_KEY = 'synara_user_prefs';

  const [preferences, setPreferencesState] = useState<UserPreferences>(() => {
    const stored = localStorage.getItem(STORAGE_KEY);
    return stored ? JSON.parse(stored) : DEFAULT_PREFERENCES;
  });

  const setPreference = useCallback(
    <K extends keyof UserPreferences>(key: K, value: UserPreferences[K]) => {
      setPreferencesState((prev) => {
        const updated = { ...prev, [key]: value };
        localStorage.setItem(STORAGE_KEY, JSON.stringify(updated));
        return updated;
      });
    },
    []
  );

  return { preferences, setPreference };
}
```

---

## **9. CONFIGURATION LOADING**

### **9.1 Load Order**

<!-- code: typescript | standard: UCONF-001 §9.1 -->
```typescript
/**
 * Configuration Load Order
 * @standard UCONF-001 §9.1
 * Priority: Base → Tenant → User
 */
async function loadUIConfig(tenantId: string, userId: string): Promise<UIConfig> {
  // 1. Load base configuration
  const baseConfig = await fetchBaseConfig();

  // 2. Apply tenant overrides
  const tenantConfig = await fetchTenantConfig(tenantId);
  const mergedConfig = deepMerge(baseConfig, tenantConfig);

  // 3. Apply user preferences (limited scope)
  const userPrefs = loadUserPreferences(userId);
  const finalConfig = applyUserPreferences(mergedConfig, userPrefs);

  // 4. Apply CSS custom properties
  applyTokensToDOM(finalConfig.theme);

  return finalConfig;
}
```

### **9.2 Runtime Updates**

<!-- code: typescript | standard: UCONF-001 §9.2 -->
```typescript
/**
 * Runtime Configuration Updates
 * @standard UCONF-001 §9.2
 */
function applyTokensToDOM(theme: ThemeConfig): void {
  const root = document.documentElement;

  // Apply color tokens
  Object.entries(flattenColors(theme.colors)).forEach(([key, value]) => {
    root.style.setProperty(`--color-${key}`, value);
  });

  // Apply typography tokens
  root.style.setProperty('--font-family-ui', theme.typography.fonts.ui.family);
  root.style.setProperty('--font-family-mono', theme.typography.fonts.mono.family);

  // Apply spacing tokens
  Object.entries(theme.spacing).forEach(([key, value]) => {
    root.style.setProperty(`--spacing-${key}`, value);
  });
}
```

---

## **10. ACCEPTANCE CRITERIA**

UCONF-001 is implementation-ready when:

- [ ] Base theme configuration loads (§4)
- [ ] Layout configuration applies (§5)
- [ ] Cognitive context syncs with modules (§6)
- [ ] Tenant overrides merge correctly (§7)
- [ ] User preferences persist (§8)
- [ ] CSS tokens apply to DOM (§9)
- [ ] Configuration hot-reloads without page refresh

---

## **END OF UCONF-001**

**Status:** Draft - Ready for implementation
**Implements:** UIX-001 §11 Design System runtime

⟡ S Y N A R A / configuration for intelligence
