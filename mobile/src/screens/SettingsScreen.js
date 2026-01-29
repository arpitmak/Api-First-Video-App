import React, { useEffect, useState } from "react";
import { View, Text, Pressable, StyleSheet } from "react-native";
import { me, logout } from "../api/auth";
import { clearToken } from "../storage/tokenStorage";
import Loader from "../components/Loader";

const SettingsScreen = ({ setToken }) => {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadProfile = async () => {
      try {
        const data = await me();
        setProfile(data);
      } catch (error) {
        setProfile(null);
      } finally {
        setLoading(false);
      }
    };
    loadProfile();
  }, []);

  const handleLogout = async () => {
    try {
      await logout();
    } catch (error) {
      // Ignore network errors on logout for thin client.
    } finally {
      await clearToken();
      setToken(null);
    }
  };

  if (loading) {
    return <Loader />;
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Account</Text>
      <View style={styles.card}>
        <Text style={styles.label}>Name</Text>
        <Text style={styles.value}>{profile?.name || "-"}</Text>
        <Text style={styles.label}>Email</Text>
        <Text style={styles.value}>{profile?.email || "-"}</Text>
      </View>
      <Pressable style={styles.button} onPress={handleLogout}>
        <Text style={styles.buttonText}>Logout</Text>
      </Pressable>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 24,
    backgroundColor: "#F7FAFC",
  },
  title: {
    fontSize: 22,
    fontWeight: "700",
    color: "#102A43",
    marginBottom: 16,
  },
  card: {
    backgroundColor: "#FFFFFF",
    borderRadius: 16,
    padding: 16,
    marginBottom: 24,
    borderWidth: 1,
    borderColor: "#E2E8F0",
  },
  label: {
    fontSize: 12,
    color: "#7B8794",
    marginTop: 12,
  },
  value: {
    fontSize: 16,
    color: "#102A43",
  },
  button: {
    backgroundColor: "#D64545",
    paddingVertical: 14,
    borderRadius: 12,
    alignItems: "center",
  },
  buttonText: {
    color: "#FFFFFF",
    fontSize: 16,
    fontWeight: "600",
  },
});

export default SettingsScreen;
