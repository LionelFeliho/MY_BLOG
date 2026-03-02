import type { Metadata } from "next";
import { getAPIEntries } from "@/lib/api";

export const metadata: Metadata = {
  title: "API Catalog",
  description: "Catalog of public APIs and metadata."
};

export default async function APICatalogPage() {
  const entries = await getAPIEntries();

  return (
    <section>
      <h1 className="text-3xl font-semibold">API Catalog</h1>
      <p className="mt-2 text-slatebrand-200">Public API inventory with domain, docs, and source metadata.</p>

      <div className="mt-8 grid gap-4 md:grid-cols-2">
        {entries.results.map((entry) => (
          <article key={entry.id} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/70 p-5">
            <h2 className="text-xl font-semibold">{entry.name}</h2>
            <p className="mt-3 text-sm text-slatebrand-200">{entry.description}</p>
            <div className="mt-4 space-y-2 text-sm">
              <a className="block text-accent-400 hover:underline" href={`https://${entry.subdomain_url}`} target="_blank" rel="noreferrer">
                {entry.subdomain_url}
              </a>
              {entry.docs_url && (
                <a className="block text-slatebrand-200 hover:underline" href={entry.docs_url} target="_blank" rel="noreferrer">
                  Docs
                </a>
              )}
              {entry.github_url && (
                <a className="block text-slatebrand-200 hover:underline" href={entry.github_url} target="_blank" rel="noreferrer">
                  GitHub
                </a>
              )}
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
