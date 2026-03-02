import type { Metadata } from "next";
import Link from "next/link";
import { getProjects } from "@/lib/api";

export const metadata: Metadata = {
  title: "Projects",
  description: "Portfolio of engineering and quantitative projects."
};

export default async function ProjectsPage() {
  const projects = await getProjects();

  return (
    <section>
      <h1 className="text-3xl font-semibold">Projects</h1>
      <p className="mt-2 text-slatebrand-200">Production and exploratory projects with XVA and risk analytics focus.</p>
      <div className="mt-8 grid gap-4 md:grid-cols-2">
        {projects.results.map((project) => (
          <article key={project.id} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/70 p-5">
            <h2 className="text-xl font-semibold">
              <Link className="hover:text-accent-400" href={`/projects/${project.slug}`}>
                {project.name}
              </Link>
            </h2>
            <p className="mt-3 text-slatebrand-200">{project.short_desc}</p>
            <div className="mt-4 flex flex-wrap gap-2">
              {project.tech_stack.map((tech) => (
                <span key={tech} className="rounded-full border border-slatebrand-700 px-3 py-1 text-xs text-slatebrand-200">
                  {tech}
                </span>
              ))}
            </div>
          </article>
        ))}
        {projects.results.length === 0 && <p className="text-slatebrand-200">No projects published yet.</p>}
      </div>
    </section>
  );
}
