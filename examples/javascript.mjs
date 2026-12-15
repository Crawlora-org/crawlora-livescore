import { LiveScoreClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LiveScoreClient({ apiKey });

  const sports = await client.sports({  });
  console.log("sports", sports);
  const liveScores = await client.liveScores({ sport: "football" });
  console.log("liveScores", liveScores);
