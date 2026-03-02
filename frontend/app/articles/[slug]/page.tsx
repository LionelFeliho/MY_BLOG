import type { Metadata } from "next";
import Image from "next/image";
import { notFound } from "next/navigation";
import { getArticle, getArticles } from "@/lib/api";

type Props = {
  params: {
    slug: string;
  };
};

export const dynamicParams = false;

export async function generateStaticParams() {
  const data = await getArticles();
  return data.results.map((article) => ({ slug: article.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const article = await getArticle(params.slug);
  if (!article) {
    return { title: "Article Not Found" };
  }
  return {
    title: article.seo_title || article.title,
    description: article.seo_description || article.excerpt
  };
}

export default async function ArticleDetailPage({ params }: Props) {
  const article = await getArticle(params.slug);
  if (!article) {
    notFound();
  }

  return (
    <article className="space-y-6">
      <header className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <p className="text-sm uppercase tracking-wider text-accent-400">{article.category}</p>
        <h1 className="mt-2 text-3xl font-semibold">{article.title}</h1>
        <p className="mt-3 text-slatebrand-200">{article.excerpt}</p>
        <div className="mt-3 flex flex-wrap gap-2">
          {article.tags.map((tag) => (
            <span key={tag} className="rounded-full border border-slatebrand-700 px-3 py-1 text-xs text-slatebrand-200">
              #{tag}
            </span>
          ))}
        </div>
      </header>

      {article.hero_image_url && (
        <div className="overflow-hidden rounded-2xl border border-slatebrand-700">
          <Image alt={article.title} src={article.hero_image_url} width={1200} height={675} className="h-auto w-full" />
        </div>
      )}

      <section className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h2 className="text-xl font-semibold">Article</h2>
        <p className="mt-3 whitespace-pre-line leading-8 text-slatebrand-200">{article.body}</p>
      </section>

      {article.youtube_links.length > 0 && (
        <section className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
          <h2 className="text-xl font-semibold">Related Videos</h2>
          <ul className="mt-3 space-y-2">
            {article.youtube_links.map((link) => (
              <li key={link}>
                <a className="text-accent-400 hover:underline" href={link} target="_blank" rel="noreferrer">
                  {link}
                </a>
              </li>
            ))}
          </ul>
        </section>
      )}
    </article>
  );
}
