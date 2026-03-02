import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Experience and CV",
  description: "Experience timeline and CV overview."
};

const timeline = [
  {
    period: "2022 - Present",
    title: "Senior XVA Trader",
    points: [
      "Owned SIMM optimization initiatives across cleared and bilateral portfolios.",
      "Partnered with quant/dev teams to productionize risk explain tooling.",
      "Led stress-testing and intraday margin forecasting practices."
    ]
  },
  {
    period: "2019 - 2022",
    title: "XVA Trader",
    points: [
      "Managed CVA/FVA hedging strategies and desk-level attribution.",
      "Built valuation controls and dispute analytics with technology teams.",
      "Created liquidity-aware reporting for collateral and funding risks."
    ]
  },
  {
    period: "2017 - 2019",
    title: "Associate, XVA",
    points: [
      "Supported pricing and sensitivities for derivatives books.",
      "Automated exposure drill-down and scenario analysis scripts.",
      "Delivered cross-functional analytics for front office and risk."
    ]
  }
];

export default function ExperiencePage() {
  return (
    <section>
      <h1 className="text-3xl font-semibold">Experience / CV</h1>
      <div className="mt-8 space-y-4">
        {timeline.map((item) => (
          <article key={item.period} className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-6">
            <p className="text-sm uppercase tracking-widest text-accent-400">{item.period}</p>
            <h2 className="mt-2 text-xl font-semibold">{item.title}</h2>
            <ul className="mt-3 list-disc space-y-2 pl-5 text-slatebrand-200">
              {item.points.map((point) => (
                <li key={point}>{point}</li>
              ))}
            </ul>
          </article>
        ))}
      </div>
    </section>
  );
}
