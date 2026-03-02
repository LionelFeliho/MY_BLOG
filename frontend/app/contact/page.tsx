import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Contact",
  description: "Contact Lionel Feliho."
};

export default function ContactPage() {
  return (
    <section className="grid gap-6 md:grid-cols-2">
      <article className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h1 className="text-3xl font-semibold">Contact</h1>
        <p className="mt-3 text-slatebrand-200">
          For collaboration, speaking, or technical consulting inquiries, use the form or email directly.
        </p>
        <p className="mt-6 text-sm text-slatebrand-200">
          Email:
          <a className="ml-2 text-accent-400 hover:underline" href="mailto:contact@lionel-feliho.com">
            contact@lionel-feliho.com
          </a>
        </p>
      </article>

      <article className="rounded-2xl border border-slatebrand-700 bg-slatebrand-900/70 p-8">
        <h2 className="text-xl font-semibold">Send a message</h2>
        <form className="mt-4 space-y-4" action="mailto:contact@lionel-feliho.com" method="post" encType="text/plain">
          <label className="block text-sm text-slatebrand-200" htmlFor="name">
            Name
          </label>
          <input
            id="name"
            name="name"
            type="text"
            required
            className="w-full rounded border border-slatebrand-700 bg-slatebrand-950 px-3 py-2 text-slatebrand-200"
          />

          <label className="block text-sm text-slatebrand-200" htmlFor="email">
            Email
          </label>
          <input
            id="email"
            name="email"
            type="email"
            required
            className="w-full rounded border border-slatebrand-700 bg-slatebrand-950 px-3 py-2 text-slatebrand-200"
          />

          <label className="block text-sm text-slatebrand-200" htmlFor="message">
            Message
          </label>
          <textarea
            id="message"
            name="message"
            rows={5}
            required
            className="w-full rounded border border-slatebrand-700 bg-slatebrand-950 px-3 py-2 text-slatebrand-200"
          />

          <button className="rounded bg-accent-500 px-4 py-2 font-medium text-slatebrand-950" type="submit">
            Send
          </button>
        </form>
      </article>
    </section>
  );
}
