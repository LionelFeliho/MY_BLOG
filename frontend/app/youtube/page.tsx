import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "YouTube",
  description: "YouTube channels, playlists, and embedded content."
};

const channels = [
  {
    name: "Lionel Feliho",
    url: "https://www.youtube.com/@lionelfeliho",
    notes: "Primary channel for XVA and quant engineering walkthroughs."
  },
  {
    name: "Desk Engineering Notes",
    url: "https://www.youtube.com/@desk-engineering-notes",
    notes: "Supplementary channel for tooling and platform demos."
  }
];

const playlists = [
  {
    title: "XVA Fundamentals",
    youtubeUrl: "https://www.youtube.com/playlist?list=PLXVAFundamentals",
    embedUrl: "https://www.youtube.com/embed/videoseries?list=PLXVAFundamentals"
  },
  {
    title: "ISDA SIMM Deep Dive",
    youtubeUrl: "https://www.youtube.com/playlist?list=PLISDASIMM",
    embedUrl: "https://www.youtube.com/embed/videoseries?list=PLISDASIMM"
  }
];

export default function YouTubePage() {
  return (
    <section className="space-y-6">
      <header className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h1 className="text-3xl font-semibold">YouTube</h1>
        <p className="mt-2 text-slatebrand-200">Channels and playlists for trading, risk analytics, and platform engineering.</p>
      </header>

      <div className="grid gap-4 md:grid-cols-2">
        {channels.map((channel) => (
          <article key={channel.url} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/70 p-5">
            <h2 className="text-xl font-semibold">{channel.name}</h2>
            <p className="mt-2 text-sm text-slatebrand-200">{channel.notes}</p>
            <a className="mt-4 inline-block text-accent-400 hover:underline" href={channel.url} target="_blank" rel="noreferrer">
              Open channel
            </a>
          </article>
        ))}
      </div>

      <div className="grid gap-6 md:grid-cols-2">
        {playlists.map((playlist) => (
          <article key={playlist.youtubeUrl} className="rounded-xl border border-slatebrand-700 bg-slatebrand-900/70 p-5">
            <h2 className="text-xl font-semibold">{playlist.title}</h2>
            <a className="mt-2 inline-block text-sm text-accent-400 hover:underline" href={playlist.youtubeUrl} target="_blank" rel="noreferrer">
              Playlist link
            </a>
            <div className="mt-4 overflow-hidden rounded border border-slatebrand-700">
              <iframe
                className="aspect-video w-full"
                src={playlist.embedUrl}
                title={playlist.title}
                loading="lazy"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
              />
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
