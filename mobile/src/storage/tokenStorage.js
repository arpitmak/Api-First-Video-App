import * as SecureStore from "expo-secure-store";

const TOKEN_KEY = "video_app_token";

export const getToken = async () => {
  try {
    return await SecureStore.getItemAsync(TOKEN_KEY);
  } catch (error) {
    return null;
  }
};

export const setToken = async (token) => {
  try {
    if (!token) {
      await SecureStore.deleteItemAsync(TOKEN_KEY);
      return;
    }
    await SecureStore.setItemAsync(TOKEN_KEY, token);
  } catch (error) {
    // Silent fail for storage errors in thin client.
  }
};

export const clearToken = async () => {
  try {
    await SecureStore.deleteItemAsync(TOKEN_KEY);
  } catch (error) {
    // Silent fail for storage errors in thin client.
  }
};
