import React from "react";
import { View, Text, StyleSheet, Dimensions } from "react-native";
import { Video, ResizeMode } from "expo-av";
import { API_BASE_URL } from "../config/env";

const { width } = Dimensions.get("window");

const VideoPlayerScreen = ({ route, token }) => {
  const { video } = route.params || {};

  if (!video) {
    return (
      <View style={styles.container}>
        <Text style={styles.error}>Video data unavailable.</Text>
      </View>
    );
  }

  const streamUrl = `${API_BASE_URL}/video/${video.id}/stream?token=${encodeURIComponent(
    video.playback_token
  )}`;

  return (
    <View style={styles.container}>
      <Video
        source={{
          uri: streamUrl,
          headers: { Authorization: `Bearer ${token}` },
        }}
        style={styles.video}
        useNativeControls
        resizeMode={ResizeMode.CONTAIN}
        shouldPlay
      />
      <View style={styles.meta}>
        <Text style={styles.title}>{video.title}</Text>
        <Text style={styles.description}>{video.description}</Text>
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#0F172A",
  },
  video: {
    width,
    height: width * 0.56,
    backgroundColor: "#0B0F1A",
  },
  meta: {
    padding: 20,
    backgroundColor: "#FFFFFF",
    flex: 1,
  },
  title: {
    fontSize: 20,
    fontWeight: "700",
    color: "#102A43",
    marginBottom: 8,
  },
  description: {
    fontSize: 15,
    color: "#52606D",
  },
  error: {
    color: "#FFFFFF",
    textAlign: "center",
    marginTop: 24,
  },
});

export default VideoPlayerScreen;
