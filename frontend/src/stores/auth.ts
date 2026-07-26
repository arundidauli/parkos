import { create } from "zustand";

interface User {
  id: number;
  email: string;
  name: string;
  role: string;
}

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  login: (user: User, token: string) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  isAuthenticated: false,
  login: (user, token) => {
    sessionStorage.setItem("access_token", token);
    set({ user, isAuthenticated: true });
  },
  logout: () => {
    sessionStorage.removeItem("access_token");
    set({ user: null, isAuthenticated: false });
  },
}));
