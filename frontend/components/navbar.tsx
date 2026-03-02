import Link from "next/link";

const links = [
  { href: "/", label: "Home" },
  { href: "/about", label: "Bio/About" },
  { href: "/experience", label: "Experience/CV" },
  { href: "/projects", label: "Projects" },
  { href: "/articles", label: "Articles/Blog" },
  { href: "/api-catalog", label: "API Catalog" },
  { href: "/youtube", label: "YouTube" },
  { href: "/contact", label: "Contact" }
];

export function Navbar() {
  return (
    <header className="sticky top-0 z-40 border-b border-slatebrand-700/60 bg-slatebrand-950/90 backdrop-blur">
      <nav className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-4 px-4 py-4 text-sm md:px-8">
        <Link className="font-semibold tracking-wide text-white" href="/">
          lionel-feliho.com
        </Link>
        <ul className="flex flex-wrap items-center gap-3 text-slatebrand-200">
          {links.map((link) => (
            <li key={link.href}>
              <Link className="transition hover:text-white" href={link.href}>
                {link.label}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </header>
  );
}
