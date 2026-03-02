import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{js,ts,jsx,tsx}", "./components/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        slatebrand: {
          950: "#0A1421",
          900: "#0F1D2E",
          700: "#25486B",
          500: "#3D7AA8",
          200: "#C8D9E8"
        },
        accent: {
          500: "#DB7B2B",
          400: "#E39A5D"
        }
      }
    }
  },
  plugins: []
};

export default config;
