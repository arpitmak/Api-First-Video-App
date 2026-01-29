import React, { useEffect, useState } from "react";
import { View, Text, StyleSheet, FlatList, Pressable } from "react-native";
import client from "../api/client";
import VideoTile from "../components/VideoTile";
import Loader from "../components/Loader";

const DashboardScreen = ({ navigation }) => {
  const [videos, setVideos] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchDashboard = async () => {
    try {
      setLoading(true);
      const response = await client.get("/dashboard");
      setVideos(response.data.videos || []);
    } catch (error) {
      setVideos([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  if (loading) {
    return <Loader />;
  }

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Featured videos</Text>
        <Pressable onPress={() => navigation.navigate("Settings")}>
          <Text style={styles.link}>Settings</Text>
        </Pressable>
      </View>
      <FlatList
        data={videos}
        keyExtractor={(item) => item.id}
        renderItem={({ item }) => (
          <VideoTile
            video={item}
            onPress={() => navigation.navigate("VideoPlayer", { video: item })}
          />
        )}
        contentContainerStyle={styles.list}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#F2F6F9",
    paddingHorizontal: 20,
    paddingTop: 16,
  },
  header: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: 16,
  },
  title: {
    fontSize: 22,
    fontWeight: "700",
    color: "#102A43",
  },
  link: {
    color: "#1D4ED8",
    fontSize: 14,
  },
  list: {
    paddingBottom: 24,
  },
});

export default DashboardScreen;
