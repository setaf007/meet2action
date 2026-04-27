export default function Home() {
  return (
    <main>
      <div>{process.env.NEXT_PUBLIC_SUPABASE_URL}</div>
      <div>{process.env.NEXT_PUBLIC_API_BASE_URL}</div>
    </main>
  );
}