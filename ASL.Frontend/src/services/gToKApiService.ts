/**
 * G-to-K ASL Detection Service
 * Connects to the specialized G-to-K Recognition API
 */

const G_TO_K_API_URL = 'http://localhost:8002';

export interface GToKDetectionResponse {
  sign: string;
  confidence: number;
  landmarks: Array<{
    x: number;
    y: number;
    z: number;
    index: number;
  }>;
  has_hand: boolean;
  is_g_to_k: boolean;
}

export const predictFromBase64 = async (base64Image: string): Promise<GToKDetectionResponse> => {
  try {
    console.log('Sending detection request to G-to-K API:', G_TO_K_API_URL + '/predict/base64');
    
    const response = await fetch(`${G_TO_K_API_URL}/predict/base64`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ image: base64Image }),
    });
    
    if (!response.ok) {
      console.error('G-to-K API returned error status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('API response:', result);
    return result;
  } catch (error) {
    console.error('Error during G-to-K detection:', error);
    throw error;
  }
};

export const testAPIConnection = async (): Promise<boolean> => {
  try {
    console.log('Testing G-to-K API connection...');
    const response = await fetch(`${G_TO_K_API_URL}/health`);
    const data = await response.json();
    console.log('G-to-K API health check successful:', data);
    return true;
  } catch (error) {
    console.error('G-to-K API connection test failed:', error);
    return false;
  }
};

export const checkAPIHealth = async (): Promise<{ status: string; model_loaded: boolean }> => {
  try {
    console.log('Checking G-to-K API health...');
    const response = await fetch(`${G_TO_K_API_URL}/health`);
    
    if (!response.ok) {
      console.error('G-to-K Health check failed with status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('G-to-K Health check result:', result);
    return result;
  } catch (error) {
    console.error('Error checking G-to-K API health:', error);
    throw error;
  }
};