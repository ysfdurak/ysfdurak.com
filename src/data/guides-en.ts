// İngilizce rehberler (src/pages/en/guides/*.md). Türkçe kümeler src/data/rehber.ts'te.
// Her İngilizce rehberin ön bilgisinde topic (kısa etiket) ve alt (Türkçe karşılığı) olmalı; yoksa derleme durur.
export interface GuideEn {
  slug: string;
  url: string;
  title: string;
  description: string;
  updated: string;
  topic: string;
  group: string;
  alt: string;
  minutes: number;
}

/** Groups on the English guides page; each points to the free tool that runs in English. */
export const GUIDE_GROUPS_EN = [
  {
    id: 'ergonomics', no: '01', colour: 'blue',
    title: 'Ergonomics, noise, vibration and heat',
    summary: 'Scoring posture, lifting, desk work, noise and heat with REBA, RULA, OWAS, ROSA, the Key Indicator Method (KIM), the NIOSH lifting equation, noise and vibration exposure, WBGT and lighting, plus Fine-Kinney risk scoring. Each guide has a worked example and a free worksheet.',
    tool: { name: 'Duruş', url: 'https://durus.ysfdurak.com/en/' },
  },
  {
    id: 'time-study', no: '02', colour: 'teal',
    title: 'Time study and line balancing',
    summary: 'Time study, work sampling, takt time, balance efficiency and the Yamazumi chart, worked through on one real 13-step sewing line, with free worksheets.',
    tool: { name: 'Video Work Study', url: 'https://zaman-etudu.ysfdurak.com/?lang=en' },
  },
  {
    id: 'quality', no: '03', colour: 'purple',
    title: 'Root cause analysis',
    summary: 'Collecting possible causes with a fishbone diagram, checking them against evidence and asking why five times, with a worksheet you can fill in on the page.',
    tool: { name: 'İvme', url: 'https://ivme-en.ysfdurak.com/' },
  },
  {
    id: 'project', no: '04', colour: 'amber',
    title: 'Project scheduling and schedule risk',
    summary: 'Giving a finish date as a probability rather than a single date: three-point estimates, PERT and Monte Carlo simulation, with P50 and P85 dates.',
    tool: { name: 'Termin Olasılığı', url: 'https://termin.ysfdurak.com/?lang=en' },
  },
] as const;

export function guidesEn(): GuideEn[] {
  const files = import.meta.glob<{ frontmatter: Record<string, string>; rawContent: () => string; file: string }>(
    '../pages/en/guides/*.md',
    { eager: true },
  );
  return Object.values(files)
    .map((m) => {
      const slug = m.file.split('/').pop()!.replace(/\.md$/, '');
      const fm = m.frontmatter;
      if (!fm.topic || !fm.alt || !GUIDE_GROUPS_EN.some((g) => g.id === fm.group)) throw new Error(`English guide "${slug}" needs topic, alt and a known group in its frontmatter.`);
      const words = m.rawContent().split(/\s+/).filter(Boolean).length;
      return { slug, url: `/en/guides/${slug}/`, title: fm.title, description: fm.description, updated: fm.updated, topic: fm.topic, group: fm.group, alt: fm.alt, minutes: Math.max(1, Math.ceil(words / 200)) };
    })
    .sort((a, b) => a.title.localeCompare(b.title));
}
