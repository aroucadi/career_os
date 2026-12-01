"use client";

import React, { useState, useEffect } from "react";
import { CheckCircle2, XCircle, ArrowRight, ShieldCheck, Download, Sparkles, RefreshCw, AlertCircle, FileText } from "lucide-react";
import { trackFunnelEvent } from "@/lib/telemetry";

interface AtsCategoryScore {
  category: string;
  score: number;
  weight: number;
  description: string;
}

interface AtsScoreResponse {
  overall_score: number;
  target_role: string;
  category_scores: AtsCategoryScore[];
  matched_keywords: string[];
  missing_keywords: string[];
  fatal_gaps: string[];
  summary: string;
}

interface BulletDiff {
  id: string;
  section: string;
  original: string;
  proposed: string;
  rationale: string;
  grounding_source: string;
  target_keywords: string[];
  accepted: boolean;
}

interface DiffResponse {
  ats_score_before: number;
  ats_score_projected: number;
  target_role: string;
  total_diffs: number;
  diffs: BulletDiff[];
}

interface CompileResponse {
  status: string;
  pdf_filename: string;
  download_url: string;
  preview_url: string;
  html_preview_url: string;
  total_bullets_applied: number;
}

export function SurgicalDiffStudio() {
  const [resumeText, setResumeText] = useState("");
  const [jdText, setJdText] = useState("");
  const [targetRole, setTargetRole] = useState("");
  
  const [loading, setLoading] = useState(false);
  const [compiling, setCompiling] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [scoreData, setScoreData] = useState<AtsScoreResponse | null>(null);
  const [diffData, setDiffData] = useState<DiffResponse | null>(null);
  const [compileResult, setCompileResult] = useState<CompileResponse | null>(null);

  useEffect(() => {
    trackFunnelEvent({
      event: "onboarding_started",
      step_name: "ats_studio_entry",
      properties: { initial_view: "dropzone" }
    });
  }, []);

  const loadSample = () => {
    setTargetRole("Principal Cloud & AI Architect");
    setResumeText(
      `# Senior Software Architect\nExperienced technology leader with 12+ years of expertise.\n- Led development of scalable microservices using Python, FastAPI, and Docker.\n- Managed engineering teams and reduced incident resolution time by 45%.\n- Implemented PostgreSQL database optimizations resulting in $120k annual cloud savings.\n- Delivered CI/CD automation pipelines across AWS cloud infrastructure.`
    );
    setJdText(
      `# Principal Cloud & AI Architect\nWe are seeking an executive-level Principal Cloud & AI Architect to lead our platform modernization.\nRequirements:\n- 10+ years experience in Cloud Architecture, AWS, Kubernetes, and Docker.\n- Proven track record with Python, FastAPI, Microservices, and GraphQL.\n- Strong leadership in CI/CD automation, Security, and Governance.\n- Experience delivering LLM and Agentic AI workflows at scale.`
    );
  };

  const handleRunAudit = async () => {
    if (!resumeText.trim() || !jdText.trim()) {
      setError("Please provide both your Resume and the Target Job Description.");
      return;
    }

    setLoading(true);
    setError(null);
    setScoreData(null);
    setDiffData(null);
    setCompileResult(null);

    trackFunnelEvent({
      event: "setup_completed",
      step_name: "intake_submission",
      properties: { resume_length: resumeText.length, jd_length: jdText.length }
    });

    try {
      // 1. Fetch ATS Score
      const scoreRes = await fetch("/api/audit/ats-score", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          resume_text: resumeText,
          jd_text: jdText,
          target_role: targetRole || undefined,
        }),
      });

      if (!scoreRes.ok) {
        const errJson = await scoreRes.json().catch(() => ({}));
        throw new Error(errJson.detail || "Failed to compute ATS Score.");
      }

      const scoreJson: AtsScoreResponse = await scoreRes.json();
      setScoreData(scoreJson);

      trackFunnelEvent({
        event: "onboarding_step_completed",
        step_name: "ats_scoring",
        step_number: 1,
        properties: { score: scoreJson.overall_score }
      });

      // 2. Fetch Surgical Diffs
      const diffRes = await fetch("/api/audit/diff", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          resume_text: resumeText,
          jd_text: jdText,
          target_role: targetRole || undefined,
        }),
      });

      if (!diffRes.ok) {
        const errJson = await diffRes.json().catch(() => ({}));
        throw new Error(errJson.detail || "Failed to generate surgical diffs.");
      }

      const diffJson: DiffResponse = await diffRes.json();
      setDiffData(diffJson);

      trackFunnelEvent({
        event: "aha_moment_reached",
        step_name: "diff_view",
        properties: { diff_count: diffJson.total_diffs, score_projected: diffJson.ats_score_projected }
      });
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred during the audit.");
      trackFunnelEvent({
        event: "onboarding_abandoned",
        step_name: "audit_error",
        properties: { error: err.message }
      });
    } finally {
      setLoading(false);
    }
  };

  const toggleDiff = (diffId: string) => {
    if (!diffData) return;
    setDiffData({
      ...diffData,
      diffs: diffData.diffs.map((d) =>
        d.id === diffId ? { ...d, accepted: !d.accepted } : d
      ),
    });
  };

  const handleCompile = async () => {
    if (!diffData) return;
    setCompiling(true);
    setError(null);

    try {
      const compileRes = await fetch("/api/audit/compile", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          original_resume: resumeText,
          accepted_diffs: diffData.diffs.filter((d) => d.accepted),
          target_role: targetRole || "Senior Technology Leader",
          template_version: "v15",
        }),
      });

      if (!compileRes.ok) {
        const errJson = await compileRes.json().catch(() => ({}));
        throw new Error(errJson.detail || "PDF compilation failed.");
      }

      const resData: CompileResponse = await compileRes.json();
      setCompileResult(resData);

      trackFunnelEvent({
        event: "pdf_exported",
        step_name: "compile_pdf",
        properties: { bullets_applied: resData.total_bullets_applied }
      });
    } catch (err: any) {
      setError(err.message || "Failed to compile tailored PDF.");
    } finally {
      setCompiling(false);
    }
  };

  return (
    <div className="w-full max-w-6xl mx-auto p-4 md:p-6 space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between pb-4 border-b border-zinc-200 dark:border-zinc-800 gap-3">
        <div>
          <div className="flex items-center gap-2">
            <span className="px-2 py-0.5 text-xs font-semibold uppercase tracking-wider rounded bg-blue-100 text-blue-800 dark:bg-blue-900/40 dark:text-blue-300">
              ATS-SURGEON
            </span>
            <span className="text-xs text-zinc-500 flex items-center gap-1">
              <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
              100% Local Truth-Guard
            </span>
          </div>
          <h1 className="text-2xl font-bold tracking-tight text-zinc-900 dark:text-zinc-100 mt-1">
            Forensic ATS Audit & Surgical Diff Studio
          </h1>
          <p className="text-sm text-zinc-600 dark:text-zinc-400">
            Audit keyword densities, inspect bullet-by-bullet transformations, and export pixel-perfect ATS PDFs.
          </p>
        </div>

        <button
          type="button"
          onClick={loadSample}
          className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-md border border-zinc-300 dark:border-zinc-700 hover:bg-zinc-100 dark:hover:bg-zinc-800 text-zinc-700 dark:text-zinc-300 transition-colors"
        >
          <Sparkles className="w-3.5 h-3.5 text-amber-500" />
          Load Sample Executive Role
        </button>
      </div>

      {/* Input Panels */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Resume Input */}
        <div className="flex flex-col space-y-2 bg-white dark:bg-zinc-900 p-4 rounded-lg border border-zinc-200 dark:border-zinc-800 shadow-sm">
          <label className="text-sm font-semibold text-zinc-800 dark:text-zinc-200 flex items-center justify-between">
            <span>1. Your Current Resume (Markdown / Text)</span>
            <span className="text-xs font-normal text-zinc-500">
              {resumeText.length} chars
            </span>
          </label>
          <textarea
            value={resumeText}
            onChange={(e) => setResumeText(e.target.value)}
            placeholder="Paste your existing resume markdown or plain text here..."
            className="w-full h-44 p-3 text-xs font-mono rounded border border-zinc-200 dark:border-zinc-700 bg-zinc-50 dark:bg-zinc-950 text-zinc-900 dark:text-zinc-100 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        {/* Target JD Input */}
        <div className="flex flex-col space-y-2 bg-white dark:bg-zinc-900 p-4 rounded-lg border border-zinc-200 dark:border-zinc-800 shadow-sm">
          <div className="flex items-center justify-between">
            <label className="text-sm font-semibold text-zinc-800 dark:text-zinc-200">
              2. Target Job Description
            </label>
            <input
              type="text"
              value={targetRole}
              onChange={(e) => setTargetRole(e.target.value)}
              placeholder="Target Role Title (Optional)"
              className="px-2 py-0.5 text-xs rounded border border-zinc-200 dark:border-zinc-700 bg-zinc-50 dark:bg-zinc-950 text-zinc-800 dark:text-zinc-200 w-48"
            />
          </div>
          <textarea
            value={jdText}
            onChange={(e) => setJdText(e.target.value)}
            placeholder="Paste the target job description or requirements here..."
            className="w-full h-44 p-3 text-xs font-mono rounded border border-zinc-200 dark:border-zinc-700 bg-zinc-50 dark:bg-zinc-950 text-zinc-900 dark:text-zinc-100 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
      </div>

      {/* Action Button & Error State */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-3">
        <button
          type="button"
          onClick={handleRunAudit}
          disabled={loading || !resumeText || !jdText}
          className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-2.5 rounded-md font-semibold text-sm text-white bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow"
        >
          {loading ? (
            <>
              <RefreshCw className="w-4 h-4 animate-spin" />
              Running Forensic Dialectic Audit...
            </>
          ) : (
            <>
              <Sparkles className="w-4 h-4" />
              Run ATS Forensic Audit
            </>
          )}
        </button>

        {error && (
          <div className="w-full sm:flex-1 flex items-center gap-2 p-2.5 rounded-md bg-red-50 dark:bg-red-950/40 border border-red-200 dark:border-red-900 text-red-800 dark:text-red-300 text-xs">
            <AlertCircle className="w-4 h-4 shrink-0 text-red-600" />
            <span className="flex-1">{error}</span>
          </div>
        )}
      </div>

      {/* Results View: ATS Score & Diagnostics */}
      {scoreData && (
        <div className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            {/* Main Score Gauge */}
            <div className="bg-white dark:bg-zinc-900 p-5 rounded-lg border border-zinc-200 dark:border-zinc-800 shadow-sm flex flex-col items-center justify-center text-center">
              <span className="text-xs uppercase tracking-wider text-zinc-500 font-medium">
                ATS Match Index
              </span>
              <div className="text-4xl font-extrabold text-blue-600 dark:text-blue-400 mt-2 font-mono">
                {scoreData.overall_score}%
              </div>
              <p className="text-xs text-zinc-600 dark:text-zinc-400 mt-2">
                {scoreData.summary}
              </p>
            </div>

            {/* Category Scores */}
            <div className="md:col-span-3 bg-white dark:bg-zinc-900 p-5 rounded-lg border border-zinc-200 dark:border-zinc-800 shadow-sm grid grid-cols-1 sm:grid-cols-2 gap-3">
              {scoreData.category_scores.map((cat, idx) => (
                <div key={idx} className="p-2.5 rounded bg-zinc-50 dark:bg-zinc-950 border border-zinc-100 dark:border-zinc-800">
                  <div className="flex items-center justify-between text-xs font-semibold text-zinc-800 dark:text-zinc-200">
                    <span>{cat.category}</span>
                    <span className="font-mono text-blue-600">{cat.score}%</span>
                  </div>
                  <div className="w-full h-1.5 bg-zinc-200 dark:bg-zinc-800 rounded-full mt-1.5 overflow-hidden">
                    <div
                      className="h-full bg-blue-600 rounded-full"
                      style={{ width: `${cat.score}%` }}
                    />
                  </div>
                  <p className="text-[11px] text-zinc-500 mt-1">{cat.description}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Keywords & Gaps */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Matched Keywords */}
            <div className="p-4 rounded-lg bg-emerald-50/50 dark:bg-emerald-950/20 border border-emerald-200 dark:border-emerald-900/40">
              <span className="text-xs font-semibold text-emerald-800 dark:text-emerald-300 block mb-2">
                Matched Core Competencies ({scoreData.matched_keywords.length})
              </span>
              <div className="flex flex-wrap gap-1.5">
                {scoreData.matched_keywords.map((kw, i) => (
                  <span
                    key={i}
                    className="px-2 py-0.5 text-xs rounded-full bg-emerald-100 dark:bg-emerald-900/60 text-emerald-800 dark:text-emerald-200 font-mono"
                  >
                    ✓ {kw}
                  </span>
                ))}
              </div>
            </div>

            {/* Missing Keywords */}
            <div className="p-4 rounded-lg bg-amber-50/50 dark:bg-amber-950/20 border border-amber-200 dark:border-amber-900/40">
              <span className="text-xs font-semibold text-amber-800 dark:text-amber-300 block mb-2">
                Target ATS Keyword Deficits ({scoreData.missing_keywords.length})
              </span>
              <div className="flex flex-wrap gap-1.5">
                {scoreData.missing_keywords.map((kw, i) => (
                  <span
                    key={i}
                    className="px-2 py-0.5 text-xs rounded-full bg-amber-100 dark:bg-amber-900/60 text-amber-800 dark:text-amber-200 font-mono"
                  >
                    + {kw}
                  </span>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Surgical Diff Studio */}
      {diffData && (
        <div className="bg-white dark:bg-zinc-900 p-5 rounded-lg border border-zinc-200 dark:border-zinc-800 shadow-sm space-y-4">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-3 border-b border-zinc-100 dark:border-zinc-800">
            <div>
              <h2 className="text-lg font-bold text-zinc-900 dark:text-zinc-100">
                Surgical Diff Studio
              </h2>
              <p className="text-xs text-zinc-500">
                {diffData.total_diffs} Truth-Guarded bullet revisions generated. Projected ATS uplift:{" "}
                <span className="text-emerald-600 font-bold font-mono">
                  {diffData.ats_score_before}% → {diffData.ats_score_projected}%
                </span>
              </p>
            </div>

            <button
              type="button"
              onClick={handleCompile}
              disabled={compiling || diffData.diffs.filter((d) => d.accepted).length === 0}
              className="inline-flex items-center gap-2 px-5 py-2 text-xs font-semibold rounded-md text-white bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 transition-colors shadow"
            >
              {compiling ? (
                <>
                  <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                  Compiling PDF...
                </>
              ) : (
                <>
                  <Download className="w-3.5 h-3.5" />
                  Compile ATS Resume ({diffData.diffs.filter((d) => d.accepted).length} Bullets)
                </>
              )}
            </button>
          </div>

          {/* Diff Items List */}
          <div className="space-y-3">
            {diffData.diffs.map((diff) => (
              <div
                key={diff.id}
                className={`p-4 rounded-lg border transition-all ${
                  diff.accepted
                    ? "border-emerald-300 dark:border-emerald-800/80 bg-emerald-50/20 dark:bg-emerald-950/10"
                    : "border-zinc-200 dark:border-zinc-800 opacity-60 bg-zinc-50/50 dark:bg-zinc-900/50"
                }`}
              >
                <div className="flex items-center justify-between pb-2 border-b border-zinc-100 dark:border-zinc-800 mb-2">
                  <span className="text-xs font-medium text-zinc-500">
                    {diff.section}
                  </span>
                  <button
                    type="button"
                    onClick={() => toggleDiff(diff.id)}
                    className="inline-flex items-center gap-1 text-xs font-semibold text-zinc-700 dark:text-zinc-300 hover:text-blue-600"
                  >
                    {diff.accepted ? (
                      <>
                        <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                        Accepted
                      </>
                    ) : (
                      <>
                        <XCircle className="w-4 h-4 text-zinc-400" />
                        Declined
                      </>
                    )}
                  </button>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs font-mono">
                  {/* Original */}
                  <div className="p-2.5 rounded bg-red-50/40 dark:bg-red-950/20 border border-red-100 dark:border-red-950 text-zinc-800 dark:text-zinc-300">
                    <span className="text-[10px] font-sans font-semibold text-red-600 uppercase block mb-1">
                      Original Bullet
                    </span>
                    {diff.original}
                  </div>

                  {/* Proposed */}
                  <div className="p-2.5 rounded bg-emerald-50/40 dark:bg-emerald-950/20 border border-emerald-100 dark:border-emerald-950 text-zinc-900 dark:text-zinc-100 font-medium">
                    <span className="text-[10px] font-sans font-semibold text-emerald-600 uppercase block mb-1">
                      Proposed Truth-Guarded Upgrade
                    </span>
                    {diff.proposed}
                  </div>
                </div>

                <div className="flex flex-wrap items-center justify-between gap-2 mt-2 pt-2 text-[11px] text-zinc-500 border-t border-zinc-100 dark:border-zinc-800">
                  <span>
                    <strong>Rationale:</strong> {diff.rationale}
                  </span>
                  <span className="text-zinc-400 italic">
                    {diff.grounding_source}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* PDF Export Success Card */}
      {compileResult && (
        <div className="p-6 rounded-lg bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-800 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="space-y-1">
            <div className="flex items-center gap-2">
              <CheckCircle2 className="w-5 h-5 text-emerald-600" />
              <h3 className="text-base font-bold text-emerald-900 dark:text-emerald-100">
                Tailored ATS Resume Compiled Successfully
              </h3>
            </div>
            <p className="text-xs text-emerald-800 dark:text-emerald-300">
              Applied {compileResult.total_bullets_applied} surgical bullet improvements. Ready for download.
            </p>
          </div>

          <div className="flex items-center gap-2">
            <a
              href={compileResult.html_preview_url}
              target="_blank"
              rel="noreferrer"
              className="inline-flex items-center gap-1.5 px-4 py-2 text-xs font-semibold rounded-md border border-emerald-300 dark:border-emerald-700 bg-white dark:bg-zinc-900 text-emerald-800 dark:text-emerald-200 hover:bg-emerald-50 transition-colors"
            >
              <FileText className="w-3.5 h-3.5" />
              Preview HTML
            </a>
            <a
              href={compileResult.download_url}
              download
              className="inline-flex items-center gap-1.5 px-5 py-2 text-xs font-semibold rounded-md text-white bg-emerald-600 hover:bg-emerald-700 transition-colors shadow"
            >
              <Download className="w-3.5 h-3.5" />
              Download PDF
            </a>
          </div>
        </div>
      )}
    </div>
  );
}
