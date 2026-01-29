import React from "react";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import LoginScreen from "../screens/LoginScreen";
import SignupScreen from "../screens/SignupScreen";
import DashboardScreen from "../screens/DashboardScreen";
import VideoPlayerScreen from "../screens/VideoPlayerScreen";
import SettingsScreen from "../screens/SettingsScreen";

const Stack = createNativeStackNavigator();

const AppNavigator = ({ token, setToken }) => {
  if (!token) {
    return (
      <Stack.Navigator screenOptions={{ headerShown: false }}>
        <Stack.Screen name="Login">
          {(props) => <LoginScreen {...props} setToken={setToken} />}
        </Stack.Screen>
        <Stack.Screen name="Signup">
          {(props) => <SignupScreen {...props} setToken={setToken} />}
        </Stack.Screen>
      </Stack.Navigator>
    );
  }

  return (
    <Stack.Navigator>
      <Stack.Screen name="Dashboard" options={{ title: "Dashboard" }}>
        {(props) => <DashboardScreen {...props} />}
      </Stack.Screen>
      <Stack.Screen name="VideoPlayer" options={{ title: "Now Playing" }}>
        {(props) => <VideoPlayerScreen {...props} token={token} />}
      </Stack.Screen>
      <Stack.Screen name="Settings" options={{ title: "Settings" }}>
        {(props) => <SettingsScreen {...props} setToken={setToken} />}
      </Stack.Screen>
    </Stack.Navigator>
  );
};

export default AppNavigator;
