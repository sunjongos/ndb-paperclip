import { createDb } from "./packages/db/src/client.js";
import { companies, agents } from "./packages/db/src/schema/index.js";
import { eq } from "drizzle-orm";
import * as dotenv from "dotenv";

dotenv.config();

const url = "postgres://paperclip:paperclip@127.0.0.1:39014/paperclip"; // Assuming the embedded DB is running on localhost
// Wait, the embedded postgres port was determined dynamically or from env.
// Let's use the default or dynamically check it. Or just use the one from config.
// Wait! Before I run this, I need to know the correct connection string of the DB.
