require('dotenv').config();
const { createClient } = require('@supabase/supabase-js');

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_KEY;

if (!supabaseUrl || !supabaseKey) {
    console.error("Error: SUPABASE_URL and SUPABASE_KEY must be set in .env file");
    process.exit(1);
}

const supabase = createClient(supabaseUrl, supabaseKey);

console.log("Connected to Supabase (JavaScript)!");

async function run() {
    // Try to fetch data
    const { data, error } = await supabase
        .from('todos')
        .select('*');
    
    if (error) {
        console.error("\n[!] Could not read data. Make sure the 'todos' table exists.");
        console.error("Error details:", error.message);
    } else {
        console.log("Todos from JS:", data);
    }
}

run();
