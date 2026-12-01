/**
 * CareerOS Client-Side Privacy Telemetry Helper
 * ==============================================
 * Dispatches lightweight, anonymized funnel events to the local backend.
 * Zero external trackers (no Google Analytics, no third-party scripts).
 */

export type FunnelEventName =
  | "onboarding_started"
  | "onboarding_step_completed"
  | "onboarding_abandoned"
  | "setup_completed"
  | "aha_moment_reached"
  | "diff_action"
  | "pdf_exported"
  | "session_resumed";

interface EventPayload {
  event: FunnelEventName;
  session_id?: string;
  step_name?: string;
  step_number?: number;
  latency_ms?: number;
  properties?: Record<string, any>;
}

export async function trackFunnelEvent(payload: EventPayload): Promise<boolean> {
  if (typeof window === "undefined") return false;

  try {
    const res = await fetch("/api/telemetry/event", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    return res.ok;
  } catch (err) {
    // Fail silently in client to prevent UX interruption
    console.debug("[Telemetry] Discarded event:", payload.event);
    return false;
  }
}
