import { describe, it, expect, vi } from "vitest";
import { mount } from "@vue/test-utils";
import { createTestingPinia } from "@pinia/testing";
import AppHeader from "~/components/AppHeader.vue";

describe("AppHeader", () => {
  it("renders the main title", () => {
    const wrapper = mount(AppHeader, {
      global: {
        plugins: [
          createTestingPinia({
            initialState: {
              auth: { token: null },
            },
            // ここにあった'mocks'は削除します
            stubActions: false,
          }),
        ],
        // --- ↓ useRouterのモックは、こちらのmocksプロパティに記述します ---
        mocks: {
          useRouter: () => ({
            push: vi.fn(),
          }),
        },
        // ----------------------------------------------------------------
      },
    });

    expect(wrapper.text()).toContain("AI Recipe Maker");
    expect(wrapper.text()).toContain("ログイン");
  });
});
