import { NextResponse } from 'next/server';
import axios from 'axios';

export async function POST(request) {
  // 👇 log what Next.js thinks the URL is
  console.log("DEBUG route.js request.url:", request.url);

  const { searchParams } = new URL(request.url);
  const url = searchParams.get('url');

  // 👇 log what we actually pulled out
  console.log("DEBUG route.js extracted url param:", url);

  if (!url) {
    return NextResponse.json({ error: 'URL is required' }, { status: 400 });
  }

  try {
    const resp = await axios.post(
      `http://qr-api-service/generate-qr/?url=${encodeURIComponent(url)}`
    );
    return NextResponse.json(resp.data);
  } catch (err) {
    console.error('Proxy error in route.js:', err.message);
    return NextResponse.json({ error: 'Failed to generate QR Code' }, { status: 500 });
  }
}
