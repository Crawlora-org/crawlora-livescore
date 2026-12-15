import { LiveScoreClient } from "../src/index.js";

const client = new LiveScoreClient({ apiKey: "test-key" });
void client.competition({"path": "sample"});
void client.request("livescore-competition", {"path": "sample"});
const streamResponse: Promise<Response> = client.request("livescore-competition", {"path": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("livescore-competition", {"path": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.competition({"path": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("livescore-competition", {"path": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("livescore-competition", {"path": "sample"}, { responseType: "text" });
void rawText;


void client.competitions();
void client.request("livescore-competitions");
// @ts-expect-error The selected operation requires its documented params.
void client.competition();
