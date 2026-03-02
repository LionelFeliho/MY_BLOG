import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Bio and About",
  description: "Biography and background of Lionel Feliho."
};

export default function AboutPage() {
  return (
    <section className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
      <h1 className="text-3xl font-semibold">Bio / About</h1>
      <p className="mt-4 leading-8 text-slatebrand-200">
        I am Lionel Feliho, an XVA trader with 7 years of market and risk experience spanning CVA, FVA, and SIMM
        workflows. I focus on turning quantitative insight into robust production systems and tradable decisions.
      </p>
      <p className="mt-4 leading-8 text-slatebrand-200">
        This website is designed as both a professional profile and an engineering artifact: transparent API catalog,
        portfolio projects, and long-form notes on pricing, collateral, and counterparty risk.
      </p>
    </section>
  );
}
