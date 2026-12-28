import Constants from "expo-constants";

// In development the backend runs on the same machine as the Expo dev server,
// so reuse its host instead of hardcoding an IP address that changes.
const devHost = Constants.expoConfig?.hostUri?.split(":")[0] ?? "localhost";

// Set EXPO_PUBLIC_API_URL for builds that don't use the dev server.
export const API_BASE_URL =
  process.env.EXPO_PUBLIC_API_URL ?? `http://${devHost}:8000/api`;
