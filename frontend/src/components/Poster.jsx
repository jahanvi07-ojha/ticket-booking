import { useEffect, useState } from "react";

export default function Poster({ event }) {
  // Tries your link, then the category picture, then a free random photo.
  const sources = [event.image_url, `/posters/${event.category}.jpg`,
    `https://picsum.photos/seed/${event.code}/1280/720`].filter(Boolean);
  const [index, setIndex] = useState(0);
  useEffect(() => { setIndex(0); }, [event.id, event.image_url]);

  return (
    <>
      {sources[index] && (
        <img src={sources[index]} alt="" className="absolute inset-0 h-full w-full object-cover"
          onError={() => setIndex((current) => current + 1)} />
      )}
      <span className="absolute inset-0 bg-gradient-to-t from-[#141414] via-black/30 to-transparent" />
    </>
  );
}