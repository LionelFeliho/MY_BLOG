import type { Metadata } from "next";
import Link from "next/link";
import { getArticles } from "@/lib/api";

export const metadata: Metadata = {
  title: "Articles",
  description: "Articles and blog entries on XVA, risk, and engineering."
};

type SearchParams = {
  tag?: string;
  category?: string;
  page?: string;
};

type Props = {
  searchParams: SearchParams;
};

export default async function ArticlesPage({ searchParams }: Props) {
  const data = await getArticles(searchParams);
  const tags = Array.from(new Set(data.results.flatMap((item) => item.tags))).slice(0, 20);
  const categories = Array.from(new Set(data.results.map((item) => item.category)));

  return (
    <section className="space-y-6">
      <header className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h1 className="text-3xl font-semibold">Articles / Blog</h1>
        <p className="mt-2 text-slatebrand-200">
          Published posts only. Drafts are managed in Django Admin and hidden from public endpoints.
        </p>
      </header>

      <div className="grid gap-6 md:grid-cols-[2fr_1fr]">
        <div className="space-y-4">
          {data.results.map((article) => (
            <article key={article.id} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/70 p-5">
              <h2 className="text-2xl font-semibold">
                <Link className="hover:text-accent-400" href={`/articles/${article.slug}`}>
                  {article.title}
                </Link>
              </h2>
              <p className="mt-3 text-slatebrand-200">{article.excerpt}</p>
              <div className="mt-3 flex flex-wrap gap-2">
                {article.tags.map((tag) => (
                  <Link
                    className="rounded-full border border-slatebrand-700 px-3 py-1 text-xs text-slatebrand-200"
                    href={`/articles?tag=${encodeURIComponent(tag)}`}
                    key={tag}
                  >
                    #{tag}
                  </Link>
                ))}
              </div>
            </article>
          ))}
          {data.results.length === 0 && <p className="text-slatebrand-200">No published articles found.</p>}
        </div>

        <aside className="space-y-4 rounded-xl border border-slatebrand-700 bg-slatebrand-900/70 p-5">
          <h3 className="text-lg font-semibold">Filters</h3>
          <div>
            <p className="mb-2 text-sm uppercase tracking-wider text-accent-400">Categories</p>
            <div className="flex flex-wrap gap-2">
              {categories.map((category) => (
                <Link
                  key={category}
                  className="rounded border border-slatebrand-700 px-2 py-1 text-xs text-slatebrand-200"
                  href={`/articles?category=${encodeURIComponent(category)}`}
                >
                  {category}
                </Link>
              ))}
            </div>
          </div>
          <div>
            <p className="mb-2 text-sm uppercase tracking-wider text-accent-400">Tags</p>
            <div className="flex flex-wrap gap-2">
              {tags.map((tag) => (
                <Link
                  key={tag}
                  className="rounded border border-slatebrand-700 px-2 py-1 text-xs text-slatebrand-200"
                  href={`/articles?tag=${encodeURIComponent(tag)}`}
                >
                  {tag}
                </Link>
              ))}
            </div>
          </div>
        </aside>
      </div>
    </section>
  );
}
