import { useEffect, useRef, useState } from "react";

import {
  ApiError,
  generateReport,
  getTodayReport,
  type Report,
} from "@/clients/reports";

const POLL_INTERVAL_MS = 2_000;
const POLL_TIMEOUT_MS = 60_000;

type ReportState =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "pending" }
  | { status: "not_found" }
  | { status: "completed"; report: Report }
  | { status: "failed"; message: string };

const wait = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

const getErrorMessage = (error: unknown) =>
  error instanceof ApiError
    ? error.message
    : "Could not reach the server. Check your connection and try again.";

/** Generates and loads today's report, polling while the backend is working on it. */
export function useTodayReport() {
  const [state, setState] = useState<ReportState>({ status: "idle" });
  const activeRun = useRef<AbortController | null>(null);

  useEffect(() => () => activeRun.current?.abort(), []);

  const run = async (shouldGenerate: boolean) => {
    // Only the latest run may update the state.
    activeRun.current?.abort();
    const controller = new AbortController();
    activeRun.current = controller;
    const { signal } = controller;

    const update = (next: ReportState) => {
      if (!signal.aborted) setState(next);
    };

    update({ status: shouldGenerate ? "pending" : "loading" });

    try {
      if (shouldGenerate) await generateReport(signal);

      const deadline = Date.now() + POLL_TIMEOUT_MS;

      while (!signal.aborted) {
        const report = await getTodayReport(signal);

        if (!report) return update({ status: "not_found" });
        if (report.status === "completed") {
          return update({ status: "completed", report });
        }
        if (report.status === "failed") {
          return update({
            status: "failed",
            message: "Report generation failed. Please try again.",
          });
        }
        if (Date.now() >= deadline) {
          return update({
            status: "failed",
            message: "The report is taking longer than expected. Check again later.",
          });
        }

        update({ status: "pending" });
        await wait(POLL_INTERVAL_MS);
      }
    } catch (error) {
      update({ status: "failed", message: getErrorMessage(error) });
    }
  };

  return {
    state,
    isBusy: state.status === "loading" || state.status === "pending",
    generate: () => run(true),
    load: () => run(false),
  };
}
