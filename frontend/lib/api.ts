export type PaginatedResponse<T> = {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
};

export type Article = {
  id: number;
  title: string;
  slug: string;
  hero_image_url: string;
  excerpt: string;
  body: string;
  tags: string[];
  category: string;
  youtube_links: string[];
  status: "draft" | "published";
  published_at: string | null;
  seo_title: string;
  seo_description: string;
  created_at: string;
  updated_at: string;
};

export type ProjectImage = {
  id: number;
  image_url: string;
  alt_text: string;
  sort_order: number;
  created_at: string;
};

export type Project = {
  id: number;
  name: string;
  slug: string;
  short_desc: string;
  long_desc: string;
  tech_stack: string[];
  links: Record<string, string>;
  status: "draft" | "published";
  featured: boolean;
  images: ProjectImage[];
  created_at: string;
  updated_at: string;
};

export type APIEntry = {
  id: number;
  name: string;
  subdomain_url: string;
  description: string;
  docs_url: string;
  github_url: string;
  status: "active" | "inactive";
  created_at: string;
  updated_at: string;
};

const API_BASE = (process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api").replace(/\/+$/, "");

async function apiFetch<T>(path: string, fallback: T): Promise<T> {
  const url = `${API_BASE}${path}`;
  try {
    const res = await fetch(url, {
      headers: { Accept: "application/json" },
      next: { revalidate: 60 }
    });

    if (!res.ok) {
      throw new Error(`API request failed (${res.status}) for ${url}`);
    }
    return (await res.json()) as T;
  } catch (error) {
    console.error(error);
    return fallback;
  }
}

export async function getArticles(params?: {
  tag?: string;
  category?: string;
  page?: string;
}): Promise<PaginatedResponse<Article>> {
  const search = new URLSearchParams();
  search.set("status", "published");
  if (params?.tag) search.set("tags", params.tag);
  if (params?.category) search.set("category", params.category);
  if (params?.page) search.set("page", params.page);
  return apiFetch<PaginatedResponse<Article>>(`/articles/?${search.toString()}`, {
    count: 0,
    next: null,
    previous: null,
    results: []
  });
}

export async function getArticle(slug: string): Promise<Article | null> {
  return apiFetch<Article | null>(`/articles/${slug}/`, null);
}

export async function getProjects(params?: {
  featured?: boolean;
  page?: string;
}): Promise<PaginatedResponse<Project>> {
  const search = new URLSearchParams();
  search.set("status", "published");
  if (typeof params?.featured === "boolean") search.set("featured", String(params.featured));
  if (params?.page) search.set("page", params.page);
  return apiFetch<PaginatedResponse<Project>>(`/projects/?${search.toString()}`, {
    count: 0,
    next: null,
    previous: null,
    results: []
  });
}

export async function getProject(slug: string): Promise<Project | null> {
  return apiFetch<Project | null>(`/projects/${slug}/`, null);
}

export async function getAPIEntries(): Promise<PaginatedResponse<APIEntry>> {
  return apiFetch<PaginatedResponse<APIEntry>>("/api-catalog/?status=active", {
    count: 0,
    next: null,
    previous: null,
    results: []
  });
}
