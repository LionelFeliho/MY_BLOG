import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { getProject, getProjects } from "@/lib/api";

type Props = {
  params: {
    slug: string;
  };
};

export const dynamicParams = false;

export async function generateStaticParams() {
  const data = await getProjects();
  return data.results.map((project) => ({ slug: project.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const project = await getProject(params.slug);
  if (!project) {
    return { title: "Project Not Found" };
  }
  return {
    title: project.name,
    description: project.short_desc
  };
}

export default async function ProjectDetailPage({ params }: Props) {
  const project = await getProject(params.slug);

  if (!project) {
    notFound();
  }

  return (
    <article className="space-y-6">
      <header className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h1 className="text-3xl font-semibold">{project.name}</h1>
        <p className="mt-3 text-slatebrand-200">{project.short_desc}</p>
        <div className="mt-4 flex flex-wrap gap-2">
          {project.tech_stack.map((tech) => (
            <span key={tech} className="rounded-full border border-slatebrand-700 px-3 py-1 text-xs text-slatebrand-200">
              {tech}
            </span>
          ))}
        </div>
      </header>

      <section className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h2 className="text-xl font-semibold">Overview</h2>
        <p className="mt-3 whitespace-pre-line leading-7 text-slatebrand-200">{project.long_desc}</p>
      </section>

      <section className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h2 className="text-xl font-semibold">Links</h2>
        <div className="mt-4 flex flex-wrap gap-3">
          {Object.entries(project.links).map(([key, value]) => (
            <a
              key={key}
              className="rounded border border-slatebrand-600 px-4 py-2 text-sm text-slatebrand-200 hover:text-accent-400"
              href={value}
              target="_blank"
              rel="noreferrer"
            >
              {key}
            </a>
          ))}
          {Object.keys(project.links).length === 0 && <p className="text-slatebrand-200">No external links.</p>}
        </div>
      </section>
    </article>
  );
}
