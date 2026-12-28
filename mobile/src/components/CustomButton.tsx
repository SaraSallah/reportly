import { Pressable, StyleSheet } from "react-native";

import { ThemedText } from "@/components/themed-text";
import { Spacing } from "@/constants/theme";
import { useTheme } from "@/hooks/use-theme";

type CustomButtonProps = {
  title: string;
  onPress: () => void;
  variant?: "primary" | "secondary";
  disabled?: boolean;
  testID?: string;
};

export default function CustomButton({
  title,
  onPress,
  variant = "primary",
  disabled = false,
  testID,
}: CustomButtonProps) {
  const theme = useTheme();
  const isPrimary = variant === "primary";

  return (
    <Pressable
      testID={testID}
      accessibilityRole="button"
      disabled={disabled}
      onPress={onPress}
      style={({ pressed }) => [
        styles.button,
        { backgroundColor: isPrimary ? theme.primary : theme.backgroundSelected },
        pressed && styles.pressed,
        disabled && styles.disabled,
      ]}
    >
      <ThemedText style={[styles.title, isPrimary && styles.primaryTitle]}>
        {title}
      </ThemedText>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  button: {
    flex: 1,
    minHeight: 52,
    paddingVertical: 12,
    paddingHorizontal: Spacing.two,
    borderRadius: 14,
    alignItems: "center",
    justifyContent: "center",
  },
  pressed: {
    opacity: 0.75,
  },
  disabled: {
    opacity: 0.5,
  },
  title: {
    fontWeight: "600",
    textAlign: "center",
  },
  primaryTitle: {
    color: "#FFFFFF",
  },
});
