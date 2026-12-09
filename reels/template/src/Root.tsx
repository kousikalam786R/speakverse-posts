import { Composition } from "remotion";
import { WhatIsThis, calculateWhatIsThisMetadata } from "./WhatIsThis";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="WhatIsThis"
        component={WhatIsThis}
        durationInFrames={900}
        fps={30}
        width={1080}
        height={1920}
        calculateMetadata={calculateWhatIsThisMetadata}
        defaultProps={{
          title: "Can you name these 6 things in English?",
          subtitle: "You see them every day. Answer before the timer ends!",
          items: [
            { image: "objects/key.svg", word: "Key", ipa: "/kiː/", answer: "It's a key." },
            { image: "objects/scissors.svg", word: "Scissors", ipa: "/ˈsɪz.əz/", answer: "They're scissors.", tip: "Always plural!" },
            { image: "objects/umbrella.svg", word: "Umbrella", ipa: "/ʌmˈbrel.ə/", answer: "It's an umbrella." },
            { image: "objects/toothbrush.svg", word: "Toothbrush", ipa: "/ˈtuːθ.brʌʃ/", answer: "It's a toothbrush." },
            { image: "objects/light_bulb.svg", word: "Light bulb", ipa: "/ˈlaɪt ˌbʌlb/", answer: "It's a light bulb." },
            { image: "objects/safety_pin.svg", word: "Safety pin", ipa: "/ˈseɪf.ti ˌpɪn/", answer: "It's a safety pin." },
          ],
          outroTitle: "How many did you get right?",
          outroCta: "Practise speaking English every day with SpeakVerse. Link in bio.",
        }}
      />
    </>
  );
};
