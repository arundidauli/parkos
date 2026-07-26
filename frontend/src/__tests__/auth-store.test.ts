import { describe, it, expect, beforeEach } from "vitest";
import { useAuthStore } from "@/stores/auth";

describe("Auth Store", () => {
  beforeEach(() => {
    useAuthStore.getState().logout();
  });

  it("starts unauthenticated", () => {
    const state = useAuthStore.getState();
    expect(state.isAuthenticated).toBe(false);
    expect(state.user).toBeNull();
  });

  it("logs in and stores user", () => {
    const user = { id: 1, email: "test@example.com", name: "Test", role: "cashier" };
    useAuthStore.getState().login(user, "fake-token");
    const state = useAuthStore.getState();
    expect(state.isAuthenticated).toBe(true);
    expect(state.user?.email).toBe("test@example.com");
  });

  it("logs out and clears user", () => {
    const user = { id: 1, email: "test@example.com", name: "Test", role: "cashier" };
    useAuthStore.getState().login(user, "fake-token");
    useAuthStore.getState().logout();
    const state = useAuthStore.getState();
    expect(state.isAuthenticated).toBe(false);
    expect(state.user).toBeNull();
  });
});
