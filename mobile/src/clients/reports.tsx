import { API_BASE_URL } from "../constants/config";

const REQUEST_TIMEOUT_MS = 10_000;

export type ReportStatus = "pending" | "completed" | "failed";

export type GeneratedReport = {
  id: number;
  day: string;
  status: ReportStatus;
  message: string;
};

export type Report = {
  id: number;
  day: string;
  status: ReportStatus;
  currency: string | null;
  rates: Record<string, number> | null;
};

export class ApiError extends Error {
  status: number;

  constructor(status: number) {
    super(`The server returned an error (${status}).`);
    this.name = "ApiError";
    this.status = status;
  }
}

/** Rejects if the request times out or `signal` is aborted. */
async function request<T>(
  path: string,
  method: "GET" | "POST",
  signal: AbortSignal,
): Promise<T> {
  const controller = new AbortController();
  const abort = () => controller.abort();
  const timeout = setTimeout(abort, REQUEST_TIMEOUT_MS);
  signal.addEventListener("abort", abort);
  if (signal.aborted) abort();

  try {
    const response = await fetch(`${API_BASE_URL}${path}`, {
      method,
      signal: controller.signal,
    });

    if (!response.ok) {
      throw new ApiError(response.status);
    }

    return (await response.json()) as T;
  } finally {
    clearTimeout(timeout);
    signal.removeEventListener("abort", abort);
  }
}

export const generateReport = (signal: AbortSignal) =>
  request<GeneratedReport>("/reports/generate/", "POST", signal);

/** Resolves to null when no report has been generated today. */
export const getTodayReport = async (
  signal: AbortSignal,
): Promise<Report | null> => {
  try {
    return await request<Report>("/reports/today/", "GET", signal);
  } catch (error) {
    if (error instanceof ApiError && error.status === 404) return null;
    throw error;
  }
};
