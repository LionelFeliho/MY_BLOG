import Link from "next/link";
import { getAPIEntries, getArticles, getProjects } from "@/lib/api";

export default async function HomePage() {
  const [articles, projects, apiCatalog] = await Promise.all([
    getArticles(),
    getProjects({ featured: true }),
    getAPIEntries()
  ]);

  return (
    <div className="space-y-12">
      <section className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8 shadow-lg shadow-slatebrand-950/30">
        <p className="mb-3 text-sm uppercase tracking-[0.2em] text-accent-400">XVA Trading and Engineering</p>
        <h1 className="text-3xl font-semibold leading-tight md:text-5xl">
          Lionel Feliho
          <span className="block text-slatebrand-200">Personal platform for XVA trading, projects, and APIs</span>
        </h1>
        <p className="mt-6 max-w-3xl text-slatebrand-200">
          I have spent the last 7 years building and operating risk-aware XVA strategies and analytics. This website
          combines market thinking, engineering artifacts, and production APIs.
        </p>
        <div className="mt-8 flex flex-wrap gap-3">
          <Link className="rounded bg-accent-500 px-4 py-2 font-medium text-slatebrand-950" href="/projects">
            Explore Projects
          </Link>
          <Link className="rounded border border-slatebrand-500 px-4 py-2 font-medium" href="/articles">
            Read Articles
          </Link>
          <a className="rounded border border-slatebrand-500 px-4 py-2 font-medium" href="/api/docs/" target="_blank">
            API Swagger
          </a>
        </div>
      </section>

      <section className="grid gap-8 md:grid-cols-2">
        <div>
          <h2 className="mb-4 text-2xl font-semibold">Featured Projects</h2>
          <div className="space-y-4">
            {projects.results.slice(0, 3).map((project) => (
              <article key={project.id} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/60 p-4">
                <h3 className="text-lg font-semibold">
                  <Link className="hover:text-accent-400" href={`/projects/${project.slug}`}>
                    {project.name}
                  </Link>
                </h3>
                <p className="mt-2 text-sm text-slatebrand-200">{project.short_desc}</p>
              </article>
            ))}
            {projects.results.length === 0 && <p className="text-slatebrand-200">No projects published yet.</p>}
          </div>
        </div>

        <div>
          <h2 className="mb-4 text-2xl font-semibold">Latest Articles</h2>
          <div className="space-y-4">
            {articles.results.slice(0, 3).map((article) => (
              <article key={article.id} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/60 p-4">
                <h3 className="text-lg font-semibold">
                  <Link className="hover:text-accent-400" href={`/articles/${article.slug}`}>
                    {article.title}
                  </Link>
                </h3>
                <p className="mt-2 text-sm text-slatebrand-200">{article.excerpt}</p>
              </article>
            ))}
            {articles.results.length === 0 && <p className="text-slatebrand-200">No articles published yet.</p>}
          </div>
        </div>
      </section>

      <section>
        <h2 className="mb-4 text-2xl font-semibold">API Catalog Snapshot</h2>
        <div className="grid gap-4 md:grid-cols-2">
          {apiCatalog.results.map((api) => (
            <article key={api.id} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/60 p-4">
              <h3 className="text-lg font-semibold">{api.name}</h3>
              <p className="mt-2 text-sm text-slatebrand-200">{api.description}</p>
              <a className="mt-3 inline-block text-sm text-accent-400 hover:underline" href={`https://${api.subdomain_url}`}>
                {api.subdomain_url}
              </a>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
