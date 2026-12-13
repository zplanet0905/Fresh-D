// 唯一呼叫後端的地方：頁面不直接 fetch，一律從這裡呼叫。
// API 契約見 docs/05-sds.md；改契約要先改 SDS。
export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`/api${path}`, init);
  if (!res.ok) {
    throw new Error(`${res.status} ${await res.text()}`);
  }
  return res.json() as Promise<T>;
}
