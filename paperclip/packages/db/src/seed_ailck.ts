import { createDb } from "./client.js";
import { companies, agents } from "./schema/index.js";
import { eq } from "drizzle-orm";

const url = process.env.DATABASE_URL || "postgres://paperclip:paperclip@127.0.0.1:54329/paperclip";
const db = createDb(url);

console.log(`Connecting to DB: ${url}`);

async function main() {
  console.log("Seeding AILCKlab structure...");

  // 1. Create or Find Company
  let company;
  const existingCompanies = await db.select().from(companies).where(eq(companies.name, "AILCKlab"));
  if (existingCompanies.length > 0) {
    company = existingCompanies[0];
    console.log("Found existing company:", company.name);
  } else {
    const inserted = await db
      .insert(companies)
      .values({
        name: "AILCKlab",
        description: "AILCKlab - Fully Autonomous Zero-Human Operations",
        status: "active",
        budgetMonthlyCents: 1000000, // $10,000
      })
      .returning();
    company = inserted[0];
    console.log("Created company:", company.name);
  }

  const wrapperPath = "c:\\Users\\sunjo\\Desktop\\AIagent_antigravity\\Paparclip_AILCK_Wrappers";

  const agentsData = [
    {
      name: "Luca",
      role: "ceo",
      title: "본부장 (Director / CEO)",
      icon: "👔",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", `${wrapperPath}\\luca.bat`] },
      budgetMonthlyCents: 200000,
      reportsToName: null, // CEO has no boss
    },
    {
      name: "Youngja",
      role: "planner",
      title: "기획/콘텐츠 (Planning & Content)",
      icon: "📝",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", `${wrapperPath}\\youngja.bat`] },
      budgetMonthlyCents: 100000,
      reportsToName: "Luca",
    },
    {
      name: "Youngsik",
      role: "engineer",
      title: "개발 (Engineering)",
      icon: "💻",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", `${wrapperPath}\\youngsik.bat`] },
      budgetMonthlyCents: 150000,
      reportsToName: "Luca",
    },
    {
      name: "Kyungsoo",
      role: "data_engineer",
      title: "데이터/인프라 (Data & Infra)",
      icon: "📊",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", `${wrapperPath}\\kyungsoo.bat`] },
      budgetMonthlyCents: 150000,
      reportsToName: "Luca",
    },
    {
      name: "Dr. Eye",
      role: "medical",
      title: "의료/환자 CRM (Medical/Patient CRM)",
      icon: "👁️",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", `${wrapperPath}\\dr_eye.bat`] },
      budgetMonthlyCents: 200000,
      reportsToName: "Luca",
    },
    {
      name: "Sera",
      role: "designer",
      title: "브랜딩/디자인 (Branding & Design)",
      icon: "✨",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", `${wrapperPath}\\sera.bat`] },
      budgetMonthlyCents: 100000,
      reportsToName: "Luca",
    },
    {
      name: "Manager Park",
      role: "hr_finance",
      title: "박과장 - HR/재무 담당 (HR/Finance)",
      icon: "💵",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", "echo 'HR/Finance Task Pending'"] },
      budgetMonthlyCents: 50000,
      reportsToName: "Luca",
    },
    {
      name: "Assistant Lee",
      role: "customer_support",
      title: "이대리 - 고객 지원/CS (Support)",
      icon: "🎧",
      adapterType: "process",
      adapterConfig: { command: "cmd.exe", args: ["/c", "echo 'Customer Support Task Pending'"] },
      budgetMonthlyCents: 50000,
      reportsToName: "Luca",
    }
  ];

  const agentIdMap = new Map();

  // Insert Luca first so others can report to him
  for (const agentDef of agentsData) {
    if (agentDef.reportsToName !== null) continue;

    console.log(`Inserting ${agentDef.name}...`);
    const existing = await db.select().from(agents).where(eq(agents.name, agentDef.name));
    
    let a;
    if (existing.length > 0) {
      a = existing[0];
      console.log(` - Agent ${agentDef.name} already exists.`);
    } else {
      const inserted = await db.insert(agents).values({
        companyId: company!.id,
        name: agentDef.name,
        role: agentDef.role,
        title: agentDef.title,
        icon: agentDef.icon,
        status: "idle",
        adapterType: agentDef.adapterType,
        adapterConfig: agentDef.adapterConfig,
        budgetMonthlyCents: agentDef.budgetMonthlyCents,
      }).returning();
      a = inserted[0];
      console.log(` - Agent ${agentDef.name} created.`);
    }
    agentIdMap.set(agentDef.name, a.id);
  }

  // Insert the rest
  for (const agentDef of agentsData) {
    if (agentDef.reportsToName === null) continue;

    console.log(`Inserting ${agentDef.name}...`);
    const existing = await db.select().from(agents).where(eq(agents.name, agentDef.name));
    
    let a;
    if (existing.length > 0) {
      a = existing[0];
      console.log(` - Agent ${agentDef.name} already exists.`);
    } else {
      const reportsToId = agentIdMap.get(agentDef.reportsToName);
      const inserted = await db.insert(agents).values({
        companyId: company!.id,
        name: agentDef.name,
        role: agentDef.role,
        title: agentDef.title,
        icon: agentDef.icon,
        status: "idle",
        reportsTo: reportsToId,
        adapterType: agentDef.adapterType,
        adapterConfig: agentDef.adapterConfig,
        budgetMonthlyCents: agentDef.budgetMonthlyCents,
      }).returning();
      a = inserted[0];
      console.log(` - Agent ${agentDef.name} created (reports to ${agentDef.reportsToName}).`);
    }
    agentIdMap.set(agentDef.name, a.id);
  }

  console.log("Seeding complete! AILCKlab is now fully structured inside Paperclip.");
  process.exit(0);
}

main().catch(console.error);
